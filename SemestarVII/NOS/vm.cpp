// ============================================================================
//  SVEU16 - sistemska virtualna masina (emulacija interpreterskom petljom)
//
//  * procesor SVEU16, 6 MHz (1 instrukcija = 1 ciklus)
//  * ROM 1 K rijeci na adresi 0x0000 (boot loader), ucitava se iz rom.bin
//  * RAM 0x0400 - 0xFFEF
//  * interapt svakih 20 ms (50 Hz)
//  * video: 256x192, 4 boje, 2 bita po pikselu, rijec = 8 piksela, od 0xE000
//  * tastatura: port 0xFFFF (ASCII kod)
//  * disk (datoteka disk.img, sektor = 256 rijeci = 512 B):
//        0xFFFE izlazni  : komanda 0 reset, 1 citaj sektor, 2 pisi sektor
//        0xFFFD izlazni  : izbor sektora
//        0xFFFC ulazno/izlazni : prenos podataka (rijec po rijec)
//  * Windows (GDI) GUI; na ostalim sistemima postoji samo "headless" test mod
// ============================================================================
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <string>
#include <thread>

// ------------------------------ konfiguracija -------------------------------
namespace cfg {
constexpr uint32_t CPU_HZ        = 6000000;
constexpr int      IRQ_PERIOD_MS = 20;
constexpr uint32_t CYCLES_FRAME  = CPU_HZ / 1000 * IRQ_PERIOD_MS;   // 120000

constexpr uint16_t ROM_SIZE   = 0x0400;     // 1 kiloriječ
constexpr uint16_t IRQ_VECTOR = 0x0002;     // adresa rutine za interapt u ROM-u

constexpr uint16_t VIDEO_BASE  = 0xE000;
constexpr int      VIDEO_W     = 256, VIDEO_H = 192;
constexpr int      VIDEO_WORDS = VIDEO_W * 2 / 16 * VIDEO_H;         // 6144

constexpr uint16_t PORT_DATA   = 0xFFFC;
constexpr uint16_t PORT_SECTOR = 0xFFFD;
constexpr uint16_t PORT_CMD    = 0xFFFE;
constexpr uint16_t PORT_KEY    = 0xFFFF;

constexpr int SECTOR_WORDS = 256;
}

// --------------------------------- disk ------------------------------------
class Disk {
public:
    bool open(const std::string& path) {
        f.open(path, std::ios::in | std::ios::out | std::ios::binary);
        return f.is_open();
    }
    void command(uint16_t c) {
        switch (c) {
        case 0: sector = 0; pos = 0; std::memset(buf, 0, sizeof buf); break;   // reset
        case 1: readSector();  break;
        case 2: writeSector(); break;
        }
    }
    void select(uint16_t s) { sector = s; pos = 0; }
    uint16_t readData()          { return buf[pos++ % cfg::SECTOR_WORDS]; }
    void     writeData(uint16_t v) { buf[pos++ % cfg::SECTOR_WORDS] = v; }
private:
    void readSector() {
        std::memset(buf, 0, sizeof buf);                // iza kraja datoteke citaju se nule
        if (f.is_open()) {
            f.clear();
            f.seekg(std::streamoff(sector) * cfg::SECTOR_WORDS * 2);
            f.read(reinterpret_cast<char*>(buf), sizeof buf);
            f.clear();
        }
        pos = 0;
    }
    void writeSector() {
        if (f.is_open()) {
            f.clear();
            f.seekp(std::streamoff(sector) * cfg::SECTOR_WORDS * 2);
            f.write(reinterpret_cast<const char*>(buf), sizeof buf);
            f.flush();
        }
        pos = 0;
    }
    std::fstream f;
    uint16_t buf[cfg::SECTOR_WORDS] = {};
    uint16_t sector = 0;
    uint32_t pos = 0;
};

// ------------------------------ virtualna masina ----------------------------
class VM {
public:
    uint16_t mem[65536] = {};
    uint16_t r[16]      = {};
    uint8_t* fb         = nullptr;               // framebuffer: 1 bajt = 1 piksel (indeks boje 0-3)
    std::atomic<uint16_t> key{0};                // zadnji pritisnuti taster (ASCII)
    std::atomic<bool> irq{false};                // interapt na cekanju
    std::atomic<bool> videoDirty{true};
    Disk disk;

    bool loadRom(const std::string& path) {
        std::ifstream f(path, std::ios::binary);
        if (!f) return false;
        f.read(reinterpret_cast<char*>(mem), cfg::ROM_SIZE * 2);
        return f.gcount() > 0;
    }
    void reset() { std::memset(r, 0, sizeof r); irq = false; }

    // ---- citanje/pisanje memorije i I/O portova ----
    uint16_t read(uint16_t a) {
        if (a < 0xFFF0) return mem[a];
        switch (a) {
        case cfg::PORT_KEY:  return key.exchange(0);       // citanje tastature brise tipku
        case cfg::PORT_DATA: return disk.readData();
        default:             return 0;
        }
    }
    void write(uint16_t a, uint16_t v) {
        if (a < cfg::ROM_SIZE) return;                     // ROM: upis se ignorise
        if (a >= 0xFFF0) {
            switch (a) {
            case cfg::PORT_CMD:    disk.command(v);   break;
            case cfg::PORT_SECTOR: disk.select(v);    break;
            case cfg::PORT_DATA:   disk.writeData(v); break;
            default: break;
            }
            return;
        }
        mem[a] = v;
        if (a >= cfg::VIDEO_BASE && a < cfg::VIDEO_BASE + cfg::VIDEO_WORDS && fb) {
            uint8_t* p = fb + (a - cfg::VIDEO_BASE) * 8;   // 8 piksela po rijeci, najvisi bitovi = lijevi piksel
            for (int k = 0; k < 8; k++) p[k] = (v >> (14 - 2 * k)) & 3;
            videoDirty = true;
        }
    }

    // ---- interpreterska petlja: izvrsi n instrukcija ----
    void run(uint32_t n) {
        while (n--) {
            if (irq.load(std::memory_order_relaxed)) {      // interapt: PC -> R14, skok na vektor
                irq = false;
                r[14] = r[15];
                r[15] = cfg::IRQ_VECTOR;
            }
            const uint16_t ir = mem[r[15]];
            const unsigned op = ir >> 12, d = (ir >> 8) & 15, s1 = (ir >> 4) & 15, s2 = ir & 15;
            r[15]++;                                        // PC pokazuje na sljedecu rijec
            switch (op) {
            case 0x0:  // LOD
                r[d] = read(r[s2]);
                if (s2 == 15 && d != 15) r[15]++;           // konstanta odmah iza instrukcije
                break;
            case 0x1: r[d] = r[s1] + r[s2]; break;          // ADD
            case 0x2: r[d] = r[s1] - r[s2]; break;          // SUB
            case 0x3: r[d] = r[s1] & r[s2]; break;          // AND
            case 0x4: r[d] = r[s1] | r[s2]; break;          // ORA
            case 0x5: r[d] = r[s1] ^ r[s2]; break;          // XOR
            case 0x6: {                                     // SHR
                unsigned n2 = r[s2] & 0xF, x = r[s1];
                switch ((r[s2] >> 4) & 3) {
                case 0: r[d] = uint16_t(int16_t(x) >> n2); break;               // aritmeticki
                case 1: r[d] = uint16_t(x >> n2); break;                        // logicki
                case 2: r[d] = uint16_t(x << n2); break;                        // ulijevo
                case 3: r[d] = uint16_t((x << n2) | (x >> (16 - n2))); break;   // rotacija (isto kao u originalnom emulatoru)
                }
                break;
            }
            case 0x7: r[d] = uint16_t(r[s1] * r[s2]); break;                    // MUL
            case 0x8: {                                     // STO
                uint16_t addr = r[s2], v = r[s1];
                write(addr, v);
                r[d] = v;
                if (s2 == 15) r[15]++;
                break;
            }
            case 0x9: if (r[s1]) r[d] = r[s2]; break;                           // MIF
            case 0xA: r[d] = r[s1] > r[s2]; break;                              // GTU
            case 0xB: r[d] = int16_t(r[s1]) > int16_t(r[s2]); break;            // GTS
            case 0xC: r[d] = r[s1] < r[s2]; break;                              // LTU
            case 0xD: r[d] = int16_t(r[s1]) < int16_t(r[s2]); break;            // LTS
            case 0xE: r[d] = r[s1] == r[s2]; break;                             // EQU
            case 0xF: { uint16_t a = r[s1], b = r[s2]; r[d] = a; r[15] = b; break; }   // MAJ
            }
        }
    }
    // jedan "frame" = 20 ms = 120000 ciklusa, na kraju frame-a generise se interapt
    void runFrame() { run(cfg::CYCLES_FRAME); irq = true; }
};

// ---------------------------- zajednicko za oba moda ------------------------
static VM vm;
static std::atomic<bool> running{true};

static void cpuThread(void (*onVideo)()) {
    using clk = std::chrono::steady_clock;
    auto next = clk::now();
    while (running) {
        vm.runFrame();
        if (vm.videoDirty.exchange(false) && onVideo) onVideo();
        next += std::chrono::milliseconds(cfg::IRQ_PERIOD_MS);
        auto now = clk::now();
        if (next < now) next = now;                         // zaostajemo: ne "nadoknadjuj"
        std::this_thread::sleep_until(next);
    }
}

#ifdef _WIN32
// =============================== Windows GUI ================================
#include <windows.h>

static const int SCALE = 3;                                 // 256x192 -> 768x576
static HWND   hwndMain;
static HDC    memDC;
static HBITMAP hBM;

static void requestRedraw() { InvalidateRect(hwndMain, nullptr, FALSE); }

static void createDIB() {
    struct { BITMAPINFOHEADER h; RGBQUAD c[4]; } bi = {};
    bi.h.biSize = sizeof(BITMAPINFOHEADER);
    bi.h.biWidth = cfg::VIDEO_W;
    bi.h.biHeight = -cfg::VIDEO_H;                          // top-down
    bi.h.biPlanes = 1;
    bi.h.biBitCount = 8;
    bi.h.biCompression = BI_RGB;
    bi.h.biClrUsed = 4;
    // paleta: 0 pozadina (krem), 1 crvena, 2 plava, 3 crna (tekst)
    bi.c[0] = {0xBC, 0xDE, 0xE0, 0};    // RGBQUAD je B,G,R,rezervisano
    bi.c[1] = {0x30, 0x30, 0xC0, 0};
    bi.c[2] = {0xC0, 0x60, 0x30, 0};
    bi.c[3] = {0x00, 0x00, 0x00, 0};
    HDC hdc = GetDC(hwndMain);
    void* bits = nullptr;
    hBM = CreateDIBSection(hdc, reinterpret_cast<BITMAPINFO*>(&bi), DIB_RGB_COLORS, &bits, nullptr, 0);
    memDC = CreateCompatibleDC(hdc);
    SelectObject(memDC, hBM);
    ReleaseDC(hwndMain, hdc);
    vm.fb = static_cast<uint8_t*>(bits);
    std::memset(vm.fb, 0, cfg::VIDEO_W * cfg::VIDEO_H);
}

static LRESULT CALLBACK WndProc(HWND hwnd, UINT msg, WPARAM wp, LPARAM lp) {
    switch (msg) {
    case WM_CHAR:  vm.key = uint16_t(wp & 0xFF); return 0;
    case WM_PAINT: {
        PAINTSTRUCT ps;
        HDC hdc = BeginPaint(hwnd, &ps);
        StretchBlt(hdc, 0, 0, cfg::VIDEO_W * SCALE, cfg::VIDEO_H * SCALE,
                   memDC, 0, 0, cfg::VIDEO_W, cfg::VIDEO_H, SRCCOPY);
        EndPaint(hwnd, &ps);
        return 0;
    }
    case WM_DESTROY: PostQuitMessage(0); return 0;
    }
    return DefWindowProc(hwnd, msg, wp, lp);
}

int WINAPI WinMain(HINSTANCE hInst, HINSTANCE, LPSTR, int) {
    if (!vm.loadRom("rom.bin"))   { MessageBoxA(nullptr, "Ne mogu ucitati rom.bin",   "Greska", MB_ICONERROR); return 1; }
    if (!vm.disk.open("disk.img")) { MessageBoxA(nullptr, "Ne mogu otvoriti disk.img", "Greska", MB_ICONERROR); return 1; }

    WNDCLASSEXA wc = {};
    wc.cbSize = sizeof wc;
    wc.lpfnWndProc = WndProc;
    wc.hInstance = hInst;
    wc.hCursor = LoadCursor(nullptr, IDC_ARROW);
    wc.hbrBackground = reinterpret_cast<HBRUSH>(COLOR_WINDOW + 1);
    wc.lpszClassName = "SveuVM";
    RegisterClassExA(&wc);

    RECT rc = {0, 0, cfg::VIDEO_W * SCALE, cfg::VIDEO_H * SCALE};
    AdjustWindowRect(&rc, WS_OVERLAPPED | WS_CAPTION | WS_SYSMENU | WS_MINIMIZEBOX, FALSE);
    hwndMain = CreateWindowExA(0, "SveuVM", "SVEU16 sistemska virtualna masina",
                               WS_VISIBLE | WS_OVERLAPPED | WS_CAPTION | WS_SYSMENU | WS_MINIMIZEBOX,
                               CW_USEDEFAULT, CW_USEDEFAULT, rc.right - rc.left, rc.bottom - rc.top,
                               nullptr, nullptr, hInst, nullptr);
    createDIB();
    vm.reset();
    std::thread t(cpuThread, requestRedraw);

    MSG m;
    while (GetMessage(&m, nullptr, 0, 0) > 0) { TranslateMessage(&m); DispatchMessage(&m); }
    running = false;
    t.join();
    return 0;
}

#else
// ======================= headless test mod (Linux/macOS) =====================
// ./vm rom.bin disk.img "tekst za tipkovnicu\r" broj_frameova izlaz.pgm
static uint8_t fbuf[cfg::VIDEO_W * cfg::VIDEO_H];
int main(int argc, char** argv) {
    if (argc < 5) { std::fprintf(stderr, "usage: %s rom.bin disk.img input frames [out.pgm]\n", argv[0]); return 1; }
    if (!vm.loadRom(argv[1]))  { std::fprintf(stderr, "no rom\n"); return 1; }
    if (!vm.disk.open(argv[2])) { std::fprintf(stderr, "no disk\n"); return 1; }
    std::string input = argv[3];
    for (size_t i = 0; i + 1 < input.size(); i++)           // \r i \n kao dvije cifre u shell-u
        if (input[i] == '\\' && input[i+1] == 'r') { input.replace(i, 2, "\r"); }
    int frames = std::atoi(argv[4]);
    vm.fb = fbuf; vm.reset();
    size_t ip = 0;
    for (int f = 0; f < frames; f++) {
        if (vm.key.load() == 0 && ip < input.size() && f > 20) vm.key = (uint8_t)input[ip++];
        vm.runFrame();
    }
    std::printf("ticks(0xAF01)=%u  savedpc=%04X  pc=%04X\n", vm.mem[0xAF01], vm.mem[0xAF00], vm.r[15]);
    if (argc > 5) {
        FILE* o = std::fopen(argv[5], "wb");
        std::fprintf(o, "P5\n%d %d\n3\n", cfg::VIDEO_W, cfg::VIDEO_H);
        for (int i = 0; i < cfg::VIDEO_W * cfg::VIDEO_H; i++) { uint8_t c = 3 - fbuf[i]; std::fwrite(&c, 1, 1, o); }
        std::fclose(o);
    }
    return 0;
}
#endif

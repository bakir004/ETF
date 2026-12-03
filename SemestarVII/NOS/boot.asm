; ============================================================================
; SVEU16 ROM (1 kiloriječ, adrese 0x0000-0x03FF): boot loader + obrada interapta
; Asemblira se sa:  asem boot.asm rom.bin
; ============================================================================
NSECT   CON 32        ; broj sektora koji se ucitava sa diska (32 x 256 rijeci = 8192 rijeci)
SECSZ   CON 256       ; velicina sektora u rijecima
LOADAD  CON $0400     ; odrediste u RAM-u; tu se ucitava eForth i na tu adresu se skace
SAVEPC  CON $AF00     ; RAM rijec: povratna adresa zadnjeg interapta
TICKS   CON $AF01     ; RAM rijec: brojac interapta (svakih 20 ms)

; ---- adresa 0: reset vektor -------------------------------------------------
RESET:  LOD R15,R15,R15        ; skok na BOOT
        WRD BOOT

; ---- adresa 2: interrupt vektor ---------------------------------------------
; Emulator pri interaptu radi: R14 := R15 (povratna adresa), R15 := 0x0002.
; Rutina smije mijenjati samo R13 i R14 (eForth ih ne koristi) i oslanja se na R1=1.
INTVEC: LOD R13,R13,R15
        WRD SAVEPC
        STO R14,R14,R13        ; MEM[SAVEPC] := povratna adresa
        ADD R13,R13,R1         ; R13 := TICKS
        LOD R14,R14,R13
        ADD R14,R14,R1         ; brojac++
        STO R14,R14,R13
        SUB R13,R13,R1
        LOD R14,R14,R13        ; vrati povratnu adresu
        ORA R15,R14,R14        ; povratak iz interapta

; ---- boot loader: sektori 0..NSECT-1 -> RAM od LOADAD ------------------------
BOOT:   SUB R0,R0,R0           ; R0 = 0
        EQU R1,R1,R1           ; R1 = 1
        LOD R2,R2,R15
        WRD $FFFE              ; R2 = adresa porta komande diska
        LOD R3,R3,R15
        WRD $FFFD              ; R3 = adresa porta izbora sektora
        LOD R4,R4,R15
        WRD $FFFC              ; R4 = adresa porta podataka
        LOD R5,R5,R15
        WRD LOADAD             ; R5 = trenutna odredisna adresa u RAM-u
        SUB R6,R6,R6           ; R6 = broj sektora
        LOD R7,R7,R15
        WRD NSECT              ; R7 = preostalo sektora
        LOD R8,R8,R15
        WRD SECSZ              ; R8 = rijeci po sektoru
        STO R0,R0,R2           ; komanda 0 = reset diska
        MAJ R12,R15,R15        ; R12 = adresa SECLOOP
SECLOOP: STO R6,R6,R3          ; izaberi sektor
        STO R1,R1,R2           ; komanda 1 = citaj
        ADD R9,R0,R8           ; R9 = brojac rijeci
        MAJ R10,R15,R15        ; R10 = adresa WORDLOOP
WORDLOOP: LOD R11,R11,R4       ; procitaj rijec sa porta podataka
        STO R11,R11,R5         ; upisi u RAM
        ADD R5,R5,R1
        SUB R9,R9,R1
        MIF R15,R9,R10         ; ponavljaj dok sektor nije gotov
        ADD R6,R6,R1           ; sljedeci sektor
        SUB R7,R7,R1
        MIF R15,R7,R12         ; ponavljaj dok ima sektora
        LOD R15,R15,R15        ; skoci na pocetak ucitanog OS-a
        WRD LOADAD

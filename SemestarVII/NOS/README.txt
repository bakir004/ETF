SVEU16 sistemska virtualna masina - projekat

Fajlovi:
  vm.cpp     emulator (C++), Windows GUI; na Linuxu headless test mod
  boot.asm   ROM (boot loader + interrupt rutina)  -> asembliraj u rom.bin
  forth.asm  prilagodjeni eForth (ORG $0400, tastatura 0xFFFF, video 256x192x2bpp) -> disk.img
  asem.c     asembler (ispravljena 2 buga: upis od ORG adrese, sscanf int/short)
  rom.bin, disk.img  vec asemblirano

Windows (MinGW):
  gcc asem.c -o asem.exe
  asem.exe boot.asm  rom.bin
  asem.exe forth.asm disk.img
  g++ -std=c++17 -O2 vm.cpp -o vm.exe -mwindows -lgdi32 -static
  vm.exe      (rom.bin i disk.img moraju biti u istom folderu)

Mapa memorije: 0000-03FF ROM | 0400-AEFF eForth (ucitan sa diska) | AF00 sacuvani PC interapta
 AF01 brojac interapta (Forth: AF01 @ .) | E000-F7FF video | FFFC disk podaci | FFFD sektor | FFFE komanda | FFFF tastatura

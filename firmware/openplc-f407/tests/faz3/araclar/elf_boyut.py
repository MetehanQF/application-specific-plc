"""Derleme gunlugunden ELF'i bulur, tarama yolundaki fonksiyonlarin kod boyutunu listeler.

Kullanim: python -I elf_boyut.py <log_dosyasi> [<log_dosyasi> ...]
"""
import os, re, subprocess, sys

NM = r'C:\Users\meteh\oplc-f407\data\packages\STMicroelectronics\tools\xpack-arm-none-eabi-gcc\14.2.1-1.1\bin\arm-none-eabi-nm.exe'
PAT = re.compile(r'Program_MAIN::run|::TON::operator\(\)|::TOF::operator\(\)|::TP::operator\(\)|::CTU::operator\(\)|'
                 r'::CTD::operator\(\)|::R_TRIG::operator\(\)|runtime_plc_cycle|updateInputBuffers|updateOutputBuffers')
for log in sys.argv[1:]:
    text = open(log, encoding='utf-8', errors='replace').read()
    dirs = re.findall(r'sketches\\+([0-9A-F]{32})', text)
    elf = os.path.join(os.environ['LOCALAPPDATA'], 'arduino', 'sketches', dirs[-1], 'Baremetal.ino.elf')
    out = subprocess.run([NM, '-C', '-S', '--size-sort', elf], capture_output=True, text=True).stdout
    print('==', os.path.basename(log), dirs[-1])
    for line in out.splitlines():
        parts = line.split(maxsplit=3)
        if len(parts) == 4 and PAT.search(parts[3]):
            print(f'  {int(parts[1], 16):6d} B  {parts[3]}')

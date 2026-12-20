"""Rapor sekilleri: her biri bir HTML (satir ici SVG); Edge headless ile PNG'ye cevrilir.

Kullanim: python -I gen_figs.py <cikis_klasoru> <trace.txt> <ui_png_dir> <debug_png>
"""
import json, os, sys
from html import escape

OUT, TRACE, UI, DEBUG_PNG = sys.argv[1:5]
os.makedirs(OUT, exist_ok=True)

NAVY, BLUE, LIGHT, INK, MUTED, LINE = '#17365d', '#365f91', '#e8eef6', '#232d38', '#5b6672', '#c9d3df'
GREEN, ORANGE, RED, LEDBLUE, OK = '#2e9e4f', '#e8892b', '#d6453d', '#2f6fd6', '#2e9e4f'
FONT = "font-family:'Segoe UI',Arial,sans-serif"
renders = []

def page(name, w, h, body):
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;background:#fff;{FONT};}}'
            f'</style></head><body>{body}</body></html>')
    p = os.path.join(OUT, name + '.html')
    open(p, 'w', encoding='utf-8').write(html)
    renders.append({'html': p, 'png': os.path.join(OUT, name + '.png'), 'w': w, 'h': h})

def box(x, y, w, h, title, sub='', fill=LIGHT, stroke=BLUE, tc=NAVY):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
    ty = y + h / 2 + (-6 if sub else 5)
    s += f'<text x="{x + w / 2}" y="{ty}" text-anchor="middle" font-size="15" font-weight="600" fill="{tc}">{escape(title)}</text>'
    if sub:
        s += f'<text x="{x + w / 2}" y="{ty + 19}" text-anchor="middle" font-size="12" fill="{MUTED}">{escape(sub)}</text>'
    return s

def arrow(x1, y1, x2, y2, label='', color=BLUE, dash=False):
    d = ' stroke-dasharray="5 4"' if dash else ''
    s = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2" marker-end="url(#ah)"{d}/>'
    if label:
        s += (f'<text x="{(x1 + x2) / 2}" y="{(y1 + y2) / 2 - 7}" text-anchor="middle" font-size="11.5" '
              f'fill="{MUTED}">{escape(label)}</text>')
    return s

DEFS = (f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{BLUE}"/></marker></defs>')

def svg(w, h, inner):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}{inner}</svg>'

# ---------------------------------------------------------------- 1. Derleme hatti
W, H = 1100, 330
s = ''
steps = [('Ladder (LD)', 'main.ld'), ('ST transpiler', 'editör, TypeScript'), ('STruC++ 0.7.0', 'ST → C++'),
         ('arduino-cli 1.4.1', 'STM32duino 2.12.0, GCC 14.2'), ('Baremetal.ino.bin', '~25–27 KB')]
x = 20
for i, (t, sub) in enumerate(steps):
    s += box(x, 40, 185, 70, t, sub, fill=LIGHT if i < 4 else '#e7f4ea', stroke=BLUE if i < 4 else OK)
    if i < 4:
        s += arrow(x + 185, 75, x + 213, 75)
    x += 213
s += box(250, 175, 230, 64, 'defines.h', 'PINMASK_*, MAX_*, DEBUG_BAUD')
s += box(500, 175, 230, 64, 'F407 HAL (arduino.cpp)', 'stm32_f407vg_discovery.cpp')
s += box(750, 175, 200, 64, 'Baremetal runtime', 'tarama döngüsü, Modbus')
for cx, tx in ((365, 690), (615, 720), (850, 750)):
    s += arrow(cx, 175, tx, 113, '', dash=True)
s += box(870, 262, 210, 56, 'STM32F407 Discovery', 'ST-LINK / SWD ile yükleme', fill='#fff4e5', stroke=ORANGE)
s += arrow(1050, 110, 1000, 262)
s += f'<text x="1040" y="195" font-size="11.5" fill="{MUTED}">SWD</text>'
s += box(20, 262, 300, 56, 'OpenPLC Editor (debug)', 'Modbus RTU 0x41–0x4D, 115200', fill='#fff4e5', stroke=ORANGE)
s += arrow(870, 300, 320, 300, 'USART2 (PA2/PA3) → USB-UART, COM8', color=ORANGE, dash=True)
s += f'<text x="20" y="22" font-size="13" fill="{MUTED}">Kaynak koddan doğrulandı; her proje için CLI derlemesiyle tekrarlandı</text>'
page('fig1_derleme_hatti', W, H, svg(W, H, s))

# ---------------------------------------------------------------- 2. Kart G/C haritasi
W, H = 1000, 420
s = f'<rect x="330" y="40" width="340" height="340" rx="18" fill="#f3f6fa" stroke="{BLUE}" stroke-width="2"/>'
s += f'<text x="500" y="70" text-anchor="middle" font-size="17" font-weight="700" fill="{NAVY}">STM32F407 Discovery</text>'
s += f'<text x="500" y="90" text-anchor="middle" font-size="12" fill="{MUTED}">STM32F407VG · Cortex-M4F · 168 MHz</text>'
s += f'<rect x="440" y="160" width="120" height="120" rx="6" fill="{NAVY}"/>'
s += '<text x="500" y="226" text-anchor="middle" font-size="14" fill="#fff" font-weight="600">MCU</text>'
leds = [('PD12', '%QX0.0', 'yeşil', GREEN), ('PD13', '%QX0.1', 'turuncu', ORANGE), ('PD14', '%QX0.2', 'kırmızı', RED),
        ('PD15', '%QX0.3', 'mavi', LEDBLUE)]
for i, (pin, adr, name, col) in enumerate(leds):
    y = 120 + i * 60
    s += f'<circle cx="720" cy="{y}" r="13" fill="{col}"/>'
    s += f'<line x1="670" y1="{y}" x2="707" y2="{y}" stroke="{LINE}" stroke-width="2"/>'
    s += f'<text x="745" y="{y - 2}" font-size="15" font-weight="600" fill="{INK}">{pin} · LED {name}</text>'
    s += f'<text x="745" y="{y + 16}" font-size="12.5" fill="{MUTED}">{adr} (dijital çıkış)</text>'
ins = [('PA0', '%IX0.0', 'USER butonu (kart üstü)', BLUE), ('PE7', '%IX0.1', 'jumper: GND / 3V', MUTED),
       ('PE8', '%IX0.2', 'jumper: GND / 3V', MUTED), ('PE9', '%IX0.3', 'jumper: GND / 3V', MUTED)]
for i, (pin, adr, desc, col) in enumerate(ins):
    y = 120 + i * 60
    s += f'<rect x="268" y="{y - 11}" width="22" height="22" rx="4" fill="{col}"/>'
    s += f'<line x1="290" y1="{y}" x2="330" y2="{y}" stroke="{LINE}" stroke-width="2"/>'
    s += f'<text x="255" y="{y - 2}" text-anchor="end" font-size="15" font-weight="600" fill="{INK}">{pin} · {adr}</text>'
    s += f'<text x="255" y="{y + 16}" text-anchor="end" font-size="12.5" fill="{MUTED}">{desc}</text>'
s += f'<text x="500" y="320" text-anchor="middle" font-size="12.5" fill="{INK}">Debug: USART2 PA2 (TX) / PA3 (RX) → USB-UART</text>'
s += f'<text x="500" y="340" text-anchor="middle" font-size="12.5" fill="{INK}">Yükleme: ST-LINK/V2 (SWD)</text>'
s += f'<text x="500" y="365" text-anchor="middle" font-size="11.5" fill="{MUTED}">Analog (geçici): PA1 → %IW0, PB6 → %QW0</text>'
page('fig2_kart_gc', W, H, svg(W, H, s))

# ---------------------------------------------------------------- 3. Tarama dongusu
W, H = 1000, 300
s = ''
cyc = [('Girişleri oku', 'updateInputBuffers()'), ('Programı çalıştır', 'Program_MAIN::run()'),
       ('Çıkışları yaz', 'updateOutputBuffers()'), ('IEC zamanı +20 ms', '__CURRENT_TIME_NS')]
for i, (t, sub) in enumerate(cyc):
    x = 30 + i * 240
    s += box(x, 70, 200, 70, t, sub)
    if i < 3:
        s += arrow(x + 200, 105, x + 238, 105)
s += f'<path d="M 830 140 Q 830 210 500 210 Q 130 210 130 145" fill="none" stroke="{BLUE}" stroke-width="2" marker-end="url(#ah)"/>'
s += f'<text x="500" y="200" text-anchor="middle" font-size="13" fill="{NAVY}" font-weight="600">her 20 ms (T#20ms, micros() ile)</text>'
s += box(330, 228, 340, 56, 'Kalan süre: Modbus / debug servisi', 'mbtask(), tarama dışı', fill='#fff4e5', stroke=ORANGE)
s += f'<text x="30" y="40" font-size="13" fill="{MUTED}">runtime_plc_cycle(): kooperatif zamanlayıcı; TON/TOF/TP mantıksal saati (tarama × 20 ms) kullanır</text>'
page('fig3_tarama_dongusu', W, H, svg(W, H, s))

# ---------------------------------------------------------------- 4. Otomatik test kapsami
proj = [('F2_01 Mantık (AND/OR/NOT)', 64, None), ('F2_02 SET/RESET, mühürleme', 18, None),
        ('F2_03 Kenar (R_TRIG/F_TRIG)', 22, None), ('F2_04 Zamanlayıcılar 20 ms', 26, None),
        ('F2_05 Zamanlayıcılar 10 ms', 26, None), ('F2_06 Sayaçlar', 33, '7/7'),
        ('F2_07 Kart zamanlayıcıları', 43, '6/6'), ('F2_08 Hızlı sayaç (CV)', 23, 'bekliyor')]
W, H = 1000, 60 + 46 * len(proj) + 40
s = f'<text x="20" y="28" font-size="14" font-weight="600" fill="{NAVY}">Host davranış kontrolleri (firmware C++ kodu PC’de) ve kartta fiziksel testler</text>'
mx = 70
for i, (n, c, phys) in enumerate(proj):
    y = 55 + i * 46
    s += f'<text x="290" y="{y + 20}" text-anchor="end" font-size="13.5" fill="{INK}">{escape(n)}</text>'
    bw = 420 * c / mx
    s += f'<rect x="305" y="{y + 4}" width="{bw:.0f}" height="24" rx="4" fill="{BLUE}"/>'
    s += f'<text x="{305 + bw + 8:.0f}" y="{y + 21}" font-size="13" fill="{INK}">{c}/{c} geçti</text>'
    if phys:
        col = OK if '/' in phys else MUTED
        lab = f'kart: {phys} ✓' if '/' in phys else 'kart: bekliyor'
        s += f'<rect x="830" y="{y + 3}" width="150" height="26" rx="13" fill="{col}" opacity="0.14"/>'
        s += f'<text x="905" y="{y + 21}" text-anchor="middle" font-size="12.5" font-weight="600" fill="{col}">{lab}</text>'
s += f'<text x="20" y="{H - 14}" font-size="12.5" fill="{MUTED}">Toplam 255 host kontrolü + 7 STruC++ FB birim testi geçti. Negatif kontrollerle testlerin hatayı yakaladığı doğrulandı.</text>'
page('fig4_test_kapsami', W, H, svg(W, H, s))

# ---------------------------------------------------------------- 5. F2_07 zaman diyagrami (trace)
rows = [l.split() for l in open(TRACE) if l.startswith('T ')]
data = [(int(r[1]), [int(v) for v in r[2:7]]) for r in rows]
tmax = data[-1][0] + 20
W, H = 1100, 400
L, R, top, lane = 175, 1070, 50, 62
sx = lambda t: L + (R - L) * t / tmax
names = [('PA0 USER butonu', '#5b6672'), ('PD12 yeşil · TON 2 s', GREEN), ('PD13 turuncu · TOF 2 s', ORANGE),
         ('PD14 kırmızı · TP 2 s', RED), ('PD15 mavi · flaşör 1 Hz', LEDBLUE)]
s = ''
for k in range(0, int(tmax / 1000) + 1):
    x = sx(k * 1000)
    s += f'<line x1="{x:.1f}" y1="{top - 8}" x2="{x:.1f}" y2="{top + lane * 5 - 10}" stroke="#eef1f5" stroke-width="1"/>'
    s += f'<text x="{x:.1f}" y="{top + lane * 5 + 8}" text-anchor="middle" font-size="12" fill="{MUTED}">{k} s</text>'
for j, (n, col) in enumerate(names):
    yb = top + j * lane + 40
    s += f'<text x="{L - 12}" y="{yb - 10}" text-anchor="end" font-size="13" font-weight="600" fill="{INK}">{escape(n)}</text>'
    pts, prev = [], None
    for t, v in data:
        val = v[j]
        y = yb - (30 if val else 0)
        if prev is not None and val != prev:
            pts.append(f'{sx(t):.1f},{yb - (30 if prev else 0)}')
        pts.append(f'{sx(t):.1f},{y}')
        prev = val
    pts.append(f'{sx(tmax):.1f},{yb - (30 if prev else 0)}')
    s += f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="2.4"/>'
    fill = ' '.join(pts) + f' {sx(tmax):.1f},{yb} {sx(0):.1f},{yb}'
    s += f'<polygon points="{fill}" fill="{col}" opacity="0.10"/>'
s += f'<text x="{L}" y="22" font-size="13" fill="{MUTED}">Kısa basış (1,0–1,3 s) ve 3 s uzun basış (5,0–8,0 s); firmware kodunun PC simülasyonu, 20 ms tarama</text>'
page('fig5_f207_zaman', W, H, svg(W, H, s))

# ---------------------------------------------------------------- 6. Bellek kullanimi
mem = [('Version 1 (kullanıcı)', 26352, 2836), ('F2_01', 24996, 2356), ('F2_02', 24988, 2356), ('F2_03', 25640, 2420),
       ('F2_04/05', 27328, 2880), ('F2_06', 26552, 2524), ('F2_07', 27384, 2956), ('F2_08', 26620, 2540)]
W, H = 1000, 330
s = f'<text x="20" y="26" font-size="14" font-weight="600" fill="{NAVY}">Firmware boyutu (STM32F407VG: 1 MB Flash, 128 KB ana RAM)</text>'
base, top2 = 270, 60
for i, (n, fl, ram) in enumerate(mem):
    x = 70 + i * 112
    hf = (base - top2) * fl / 30000
    s += f'<rect x="{x + 15}" y="{base - hf:.0f}" width="50" height="{hf:.0f}" fill="{BLUE}" rx="3"/>'
    s += f'<text x="{x + 40}" y="{base - hf - 7:.0f}" text-anchor="middle" font-size="12" font-weight="600" fill="{INK}">{fl / 1024:.1f} KB</text>'
    s += f'<text x="{x + 40}" y="{base + 20}" text-anchor="middle" font-size="12" fill="{INK}">{escape(n)}</text>'
    s += f'<text x="{x + 40}" y="{base + 38}" text-anchor="middle" font-size="11.5" fill="{ORANGE}">RAM {ram / 1024:.1f} KB</text>'
s += f'<line x1="60" y1="{base}" x2="980" y2="{base}" stroke="{LINE}"/>'
s += f'<text x="980" y="26" text-anchor="end" font-size="12.5" fill="{MUTED}">Flash ≈ %2–3 · RAM ≈ %2</text>'
page('fig6_bellek', W, H, svg(W, H, s))

# ---------------------------------------------------------------- 6b. F407 / F103VCT6 karsilastirmasi
# (proje, F407 flash, F407 ram, F103 flash, F103 ram) - ayni kaynaklarin iki hedef icin arduino-cli olcumu
cmp = [('Version 1', 26352, 2836, 26000, 2792), ('F2_01', 24996, 2356, 24640, 2312),
       ('F2_06', 26552, 2524, 26196, 2480), ('F2_07', 27384, 2956, 27024, 2912), ('F2_08', 26620, 2540, 26264, 2496)]
F103C = '#7a5bb5'
W, H = 1000, 590
s = f'<text x="20" y="26" font-size="14" font-weight="600" fill="{NAVY}">Aynı firmware: STM32F407VG ile STM32F103VCT6 (genel F103VCTx varyantı) karşılaştırması</text>'
base, top2 = 280, 110
for i, (n, f4, r4, f1, r1) in enumerate(cmp):
    x = 80 + i * 180
    for j, (val, col, cap) in enumerate(((f4, BLUE, 1048576), (f1, F103C, 262144))):
        h = (base - top2) * val / 30000
        bx = x + j * 58
        s += f'<rect x="{bx}" y="{base - h:.0f}" width="50" height="{h:.0f}" fill="{col}" rx="3"/>'
        s += f'<text x="{bx + 25}" y="{base - h - 22:.0f}" text-anchor="middle" font-size="11.5" font-weight="600" fill="{INK}">{val / 1024:.1f} KB</text>'
        s += f'<text x="{bx + 25}" y="{base - h - 8:.0f}" text-anchor="middle" font-size="11" fill="{col}">%{100 * val / cap:.1f}</text>'
    s += f'<text x="{x + 54}" y="{base + 20}" text-anchor="middle" font-size="12.5" fill="{INK}">{escape(n)}</text>'
s += f'<line x1="70" y1="{base}" x2="980" y2="{base}" stroke="{LINE}"/>'
s += f'<rect x="20" y="44" width="14" height="14" fill="{BLUE}"/><text x="40" y="56" font-size="12.5" fill="{INK}">F407 Flash (1 MB)</text>'
s += f'<rect x="190" y="44" width="14" height="14" fill="{F103C}"/><text x="210" y="56" font-size="12.5" fill="{INK}">F103 Flash (256 KB)</text>'
# Kapasite olcerleri: en buyuk test (F2_07)
s += f'<text x="20" y="348" font-size="13.5" font-weight="600" fill="{NAVY}">En büyük test firmware’i (F2_07) çipin ne kadarını kaplıyor?</text>'
meters = [('F407 Flash', 27384, 1048576, BLUE), ('F407 RAM (statik)', 2956, 131072, BLUE),
          ('F103 Flash', 27024, 262144, F103C), ('F103 RAM (statik)', 2912, 49152, F103C)]
for k, (n, used, cap, col) in enumerate(meters):
    y = 370 + k * 48
    pct = 100 * used / cap
    s += f'<text x="190" y="{y + 18}" text-anchor="end" font-size="13" fill="{INK}">{escape(n)}</text>'
    s += f'<rect x="205" y="{y + 4}" width="560" height="20" rx="10" fill="#eef1f5"/>'
    s += f'<rect x="205" y="{y + 4}" width="{max(8, 560 * pct / 100):.0f}" height="20" rx="10" fill="{col}"/>'
    s += (f'<text x="780" y="{y + 19}" font-size="12.5" fill="{INK}"><tspan font-weight="600">%{pct:.1f}</tspan>'
          f'  {used / 1024:.1f} / {cap // 1024} KB  ·  boş {(cap - used) / 1024:.0f} KB</text>')
s += (f'<text x="20" y="{H - 10}" font-size="11.5" fill="{MUTED}">Ölçüm: aynı derleme kaynakları arduino-cli ile iki hedef için derlendi (port değil). '
      f'RAM yalnızca statik değişkenler; yığın (stack) ve heap dahil değil.</text>')
page('fig10_f407_f103', W, H, svg(W, H, s))

# ---------------------------------------------------------------- 7. Ekran goruntusu kirpmalari
def crop(name, src, x, y, w, h, scale=1.0):
    src_url = 'file:///' + src.replace('\\', '/')
    body = (f'<div style="width:{w * scale:.0f}px;height:{h * scale:.0f}px;overflow:hidden;position:relative">'
            f'<img src="{src_url}" style="position:absolute;left:{-x * scale:.0f}px;top:{-y * scale:.0f}px;'
            f'transform-origin:0 0;transform:scale({scale})"></div>')
    page(name, int(w * scale), int(h * scale), body)

crop('fig7_f207_ladder', os.path.join(UI, 'F2_07_Kart_Zamanlayicilar.png'), 556, 350, 1000, 565, 0.85)
crop('fig9_f208_ladder', os.path.join(sys.argv[3] + '8', 'F2_08_Hizli_Sayac_CV.png'), 556, 350, 1000, 595, 0.85)
crop('fig8_canli_debug', DEBUG_PNG, 0, 0, 784, 553, 1.0)

json.dump(renders, open(os.path.join(OUT, 'renders.json'), 'w'), indent=1)
print(len(renders), 'sekil')

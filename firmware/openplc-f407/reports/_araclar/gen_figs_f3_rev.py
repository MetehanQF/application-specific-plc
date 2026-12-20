"""FAZ 3 haftalik rapor rev. 2 sekilleri (HTML -> Edge ile PNG, render.py).

Kullanim: python -I gen_figs_f3_rev.py <html_klasoru> <png_klasoru> <osiloskop_klasoru>
Tuvaller ~15 cm baski genisligine gore boyutlandirildi; 15 px yazi PDF'te ~7,5 pt olur.
"""
import json, os, sys

HTML, OUT, SCOPE = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(HTML, exist_ok=True)
os.makedirs(OUT, exist_ok=True)
NAVY, BLUE, TEAL, INK, MUTED, LINE, TRACK, ORANGE, GREEN = (
    '#17365d', '#365f91', '#2a7f8f', '#232d38', '#5b6672', '#c9d3df', '#edf1f6', '#d9822b', '#2e7d4f')
FONT = "font-family:'Segoe UI',Arial,sans-serif"
renders = []

FLASH_MAX = 1048576   # LD_MAX_SIZE (DISCO_F407VG upload.maximum_size)
RAM_MAX = 131072      # LD_MAX_DATA_SIZE: RAM bolgesi 0x20000000, CCMRAM haric
BUDGET_US = 20000.0

PROGS = [  # ad, alt etiket, Flash imaji B (.bin), statik RAM B, DWT us, osiloskop us
    ('F3_A Minimal', '1 rung', 26012, 2516, 7, 7.02),
    ('F3_B Orta', '11 rung · 7 FB', 30140, 3296, 27, 27.48),
    ('F3_C Stres', '244 rung · 120 FB', 64128, 14168, 379, 378.8),
]


def tr(x, nd=1):
    return f'{x:,.{nd}f}'.replace(',', ' ').replace('.', ',')


def page(name, w, h, body):
    p = os.path.join(HTML, name + '.html')
    open(p, 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;'
                                         f'background:#fff;{FONT}}}</style></head><body>{body}</body></html>')
    renders.append({'html': p, 'png': os.path.join(OUT, name + '.png'), 'w': w, 'h': h})


def url(p):
    return 'file:///' + p.replace(os.sep, '/')


def svg(w, h, s):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">{s}</svg>'


def text(x, y, t, size, fill=INK, weight=400, anchor='start'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}">{t}</text>')


def bar(x, y, w, h, col):
    """Taban cizgisine oturan, ust uclari 4 px yuvarlatilmis dikey cubuk."""
    r = min(4, w / 2, h)
    return (f'<path d="M{x},{y + h} V{y + r} Q{x},{y} {x + r},{y} H{x + w - r} Q{x + w},{y} {x + w},{y + r} '
            f'V{y + h} Z" fill="{col}"/>')


def memory_chart(name, title, note, key, cap, cap_label, col, vmax, step):
    W, H = 800, 330
    x0, x1, base, top = 64, 790, 236, 84
    s = text(16, 26, title, 19, NAVY, 600)
    s += text(16, 50, note, 14, MUTED)
    v = 0
    while v <= vmax:
        y = base - (base - top) * v / vmax
        s += f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{LINE}" stroke-width="{1.4 if v == 0 else 0.7}"/>'
        s += text(x0 - 10, y + 5, tr(v / 1000, 0), 14, MUTED, anchor='end')
        v += step
    slot = (x1 - x0) / 3
    for i, p in enumerate(PROGS):
        val = p[key]
        cx = x0 + slot * i + slot / 2
        bh = (base - top) * val / vmax
        s += bar(cx - 55, base - bh, 110, bh, col)
        lx, ly, anc = cx, base - bh - 28, 'middle'
        s += text(lx, ly, f'{tr(val / 1000)} KB', 19, INK, 600, anc)
        s += text(lx, ly + 19, f'%{tr(100 * val / cap, 2)} · {tr(val, 0)} B', 15, MUTED, anchor=anc)
        s += text(cx, base + 24, p[0], 16, INK, 600, 'middle')
        s += text(cx, base + 44, p[1], 14, MUTED, anchor='middle')
    s += text(16, H - 12, f'Yüzde paydası: {cap_label}. 1 KB = 1000 B.', 14, MUTED)
    page(name, W, H, svg(W, H, s))


memory_chart('f3r_fig2_flash', 'Flash kullanımı, KB (STM32F407VG)',
             'Tam Flash imajı (.bin): vektör tablosu, .text, .rodata, .ARM.exidx, .init/.fini_array, .data', 2, FLASH_MAX,
             '1 MiB = 1 048 576 B (linker FLASH bölgesi)', BLUE, 80000, 20000)
memory_chart('f3r_fig3_ram', 'Statik RAM kullanımı, KB (STM32F407VG)',
             'Derleme çıktısı: .data + .bss + .noinit — ölçülmüş yığın/heap tepe kullanımı değildir', 3, RAM_MAX,
             '128 KiB = 131 072 B (linker RAM bölgesi; CCMRAM hariç)', TEAL, 20000, 5000)

# Sekil 4: yurutme suresi (us, dogrusal) + 20 ms butce seridi
W, H = 800, 380
s = text(16, 26, 'PE10 ile işaretli bölümün yürütme süresi (µs)', 19, NAVY, 600)
s += text(16, 50, 'Osiloskop +Width; parantez içinde DWT ortalaması. Ölçek bellek grafiklerinden ayrıdır.', 14, MUTED)
x0, x1, vmax, ytop, rh = 170, 780, 400.0, 72, 54
for v in range(0, 401, 100):
    x = x0 + (x1 - x0) * v / vmax
    s += f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{ytop - 4}" y2="{ytop + 3 * rh}" stroke="{LINE}" stroke-width="{1.4 if v == 0 else 0.7}"/>'
    s += text(x, ytop + 3 * rh + 18, f'{v}', 14, MUTED, anchor='middle')
for i, p in enumerate(PROGS):
    y = ytop + i * rh
    s += text(x0 - 12, y + 21, p[0], 16, INK, 600, 'end')
    s += text(x0 - 12, y + 39, p[1], 14, MUTED, anchor='end')
    bw = max(3.0, (x1 - x0) * p[5] / vmax)
    s += f'<rect x="{x0}" y="{y + 8}" width="{bw:.1f}" height="30" rx="4" fill="{ORANGE}"/>'
    val = f'{tr(p[5], 2 if p[5] < 100 else 1)} µs'
    rest = f' (DWT {p[4]} µs) · %{tr(100 * p[5] / BUDGET_US, 3)}'
    if bw > 360:
        s += text(x0 + bw - 12, y + 29, f'{val}<tspan font-weight="400" font-size="15">{rest}</tspan>', 17, '#ffffff', 600, 'end')
    else:
        s += text(x0 + bw + 10, y + 29, f'{val}<tspan font-weight="400" font-size="15" fill="{MUTED}">{rest}</tspan>', 17, INK, 600)
yb = ytop + 3 * rh + 58
s += text(16, yb, '20 ms tarama bütçesi içinde F3_C Stres', 17, NAVY, 600)
bx0, bx1 = 16, 784
s += f'<rect x="{bx0}" y="{yb + 12}" width="{bx1 - bx0}" height="30" rx="4" fill="{TRACK}" stroke="{LINE}"/>'
cw = (bx1 - bx0) * 378.8 / BUDGET_US
s += f'<rect x="{bx0}" y="{yb + 12}" width="{cw:.1f}" height="30" rx="4" fill="{ORANGE}"/>'
s += text(bx0 + cw + 10, yb + 33, '378,8 µs = %1,894 · kalan ≈19,6 ms tarama dışı servis ve bekleme', 15, INK)
for v in range(0, 21, 5):
    x = bx0 + (bx1 - bx0) * v / 20
    s += text(x, yb + 62, f'{v} ms', 14, MUTED, anchor='start' if v == 0 else 'end' if v == 20 else 'middle')
page('f3r_fig4_yurutme', W, H, svg(W, H, s))

# Sekil 1: mimari ve olcum noktalari
W, H = 900, 316


def box(x, y, w, h, t, sub, fill='#e8eef6', stroke=BLUE):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
            + text(x + w / 2, y + h / 2 - 3, t, 17, NAVY, 600, 'middle')
            + text(x + w / 2, y + h / 2 + 18, sub, 14, MUTED, anchor='middle'))


def arrow(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{BLUE}" stroke-width="2.5" marker-end="url(#ah)"/>'


s = (f'<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
     f'<path d="M0,0 L8,4 L0,8 z" fill="{BLUE}"/></marker></defs>')
s += text(14, 22, 'Derleme hattı (bilgisayar)', 15, MUTED)
steps = [('OpenPLC Editor', 'Ladder projesi'), ('ST transpiler', 'LD → IEC ST'), ('STruC++', 'ST → C++'),
         ('Derleyici', 'arduino-cli, GCC'), ('Firmware', '.bin, SWD ile')]
bw, gap = 156, 25
for i, (t, sub) in enumerate(steps):
    x = 14 + i * (bw + gap)
    s += box(x, 34, bw, 66, t, sub, fill='#e9f4ec' if i == 4 else '#e8eef6', stroke=GREEN if i == 4 else BLUE)
    if i:
        s += arrow(x - gap + 2, 67, x - 4, 67)
ax = 14 + 4 * (bw + gap) + bw / 2
s += arrow(ax, 102, ax, 134)
s += text(ax + 10, 124, 'SWD', 14, MUTED)
s += f'<rect x="4" y="138" width="892" height="148" rx="12" fill="#fafbfd" stroke="{MUTED}" stroke-width="1.5"/>'
s += text(16, 160, 'STM32F407 Discovery — tarama döngüsü (her 20 ms, kooperatif zamanlayıcı)', 15.5, INK, 600)
cyc = [('Girişleri oku', 'PE10 → HIGH'), ('Ladder programı', 'Program_MAIN::run()'),
       ('Çıkışları yaz', 'PE10 → LOW'), ('Tarama dışı', 'Modbus / debug')]
bw2, gap2 = 196, 26
for i, (t, sub) in enumerate(cyc):
    x = 16 + i * (bw2 + gap2)
    last = i == 3
    s += box(x, 182, bw2, 66, t, sub, fill='#fdf2e6' if last else '#e8eef6', stroke=ORANGE if last else BLUE)
    if i:
        s += arrow(x - gap2 + 2, 215, x - 4, 215)
dw = 3 * bw2 + 2 * gap2 + 14
s += f'<rect x="9" y="175" width="{dw}" height="80" rx="11" fill="none" stroke="{ORANGE}" stroke-width="2" stroke-dasharray="6 5"/>'
s += text(9 + dw / 2, 276, 'Ölçülen bölüm: PE10 darbe genişliği = DWT yürütme süresi', 15, ORANGE, 600, 'middle')
s += text(14, 308, 'PE10: P1 konnektörü pin 28 (yalnız “Discovery Timing” test paketinde). Debug: USART2 → USB-UART, 115 200 baud.', 14, MUTED)
page('f3r_fig1_mimari', W, H, svg(W, H, s))

# Sekil 5: darbe genislikleri (uc osiloskop goruntusu)
shots = [('M1_Minimal_01_width_7p02us.png', 'F3_A Minimal', '7,02 µs', '2 µs/div'),
         ('M2_Orta_01_width_27p48us.png', 'F3_B Orta', '27,48 µs', '10 µs/div'),
         ('M3_Stres_01_debug_ON_width_378p8us.png', 'F3_C Stres', '378,8 µs', '100 µs/div')]
cells = ''.join(
    f'<div style="width:400px"><img src="{url(os.path.join(SCOPE, f))}" style="width:400px;display:block;border:1px solid {LINE}">'
    f'<div style="text-align:center;font-size:24px;color:{INK};margin-top:8px"><b>{t}</b>: +Width {v}</div>'
    f'<div style="text-align:center;font-size:19px;color:{MUTED};margin-top:2px">yatay ölçek {d}</div></div>'
    for f, t, v, d in shots)
page('f3r_fig5_darbe_genislikleri', 1240, 320, f'<div style="display:flex;gap:20px">{cells}</div>')

# Sekil 6: gecerli periyot olcumu ve supheli otomatik olcum yan yana
shots = [('M1_Minimal_02_debug_OFF_period_1002.png', 'a) F3_A, debug bağlı değil: geçerli',
          'Avg 19,96 · Min 19,94 · Max 20,02 ms · 1002 ölçüm'),
         ('M2_Orta_03_cursor_20ms.png', 'b) F3_B: imleçle 20 ms, otomatik Min şüpheli',
          'Otomatik Min 800 ns &lt; darbe genişliği 27,48 µs')]
cells = ''.join(
    f'<div style="width:610px"><img src="{url(os.path.join(SCOPE, f))}" style="width:610px;display:block;border:1px solid {LINE}">'
    f'<div style="text-align:center;font-size:25px;color:{INK};margin-top:8px;font-weight:600">{t}</div>'
    f'<div style="text-align:center;font-size:22px;color:{MUTED};margin-top:2px">{n}</div></div>'
    for f, t, n in shots)
page('f3r_fig6_periyot', 1240, 460, f'<div style="display:flex;gap:20px">{cells}</div>')

json.dump(renders, open(os.path.join(HTML, 'renders.json'), 'w'), indent=1)
print(len(renders))

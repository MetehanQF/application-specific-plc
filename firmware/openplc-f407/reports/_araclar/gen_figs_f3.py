"""FAZ 3 haftalik rapor sekilleri (HTML -> Edge ile PNG)."""
import json, os, sys

OUT, SCOPE = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
NAVY, BLUE, INK, MUTED, LINE, ORANGE, GREEN = '#17365d', '#365f91', '#232d38', '#5b6672', '#c9d3df', '#e8892b', '#2e9e4f'
FONT = "font-family:'Segoe UI',Arial,sans-serif"
renders = []

def page(name, w, h, body):
    p = os.path.join(OUT, name + '.html')
    open(p, 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;'
                                         f'background:#fff;{FONT}}}</style></head><body>{body}</body></html>')
    renders.append({'html': p, 'png': os.path.join(OUT, name + '.png'), 'w': w, 'h': h})

def url(p):
    return 'file:///' + p.replace(os.sep, '/')

# 1. Uc darbe genisligi yan yana
shots = [('M1_Minimal_01_width_7p02us.png', 'F3_A Minimal', '7,02 µs'),
         ('M2_Orta_01_width_27p48us.png', 'F3_B Orta', '27,48 µs'),
         ('M3_Stres_01_debug_ON_width_378p8us.png', 'F3_C Stres', '378,8 µs')]
cells = ''.join(
    f'<div style="width:400px"><img src="{url(os.path.join(SCOPE, f))}" style="width:400px;display:block;border:1px solid {LINE}">'
    f'<div style="text-align:center;font-size:15px;color:{INK};margin-top:6px"><b>{t}</b> — PE10 darbe genişliği {v}</div></div>'
    for f, t, v in shots)
page('f3_fig1_darbe_genislikleri', 1240, 300, f'<div style="display:flex;gap:20px;padding:0">{cells}</div>')

# 2. Yurutme suresi ve 20 ms butce
data = [('F3_A Minimal', '1 rung', 7, 7.02), ('F3_B Orta', '11 rung, 7 FB', 27, 27.48),
        ('F3_C Stres', '244 rung, 120 FB', 379, 378.8)]
W, H = 1000, 330
s = f'<text x="20" y="28" font-size="15" font-weight="600" fill="{NAVY}">Tarama yürütme süresi (PE10 işaretli bölüm) ve 20 ms bütçe kullanımı</text>'
mx = 400.0
for i, (n, sub, dwt, sc) in enumerate(data):
    y = 70 + i * 80
    s += f'<text x="200" y="{y + 16}" text-anchor="end" font-size="14" font-weight="600" fill="{INK}">{n}</text>'
    s += f'<text x="200" y="{y + 34}" text-anchor="end" font-size="12" fill="{MUTED}">{sub}</text>'
    for j, (v, col, lab) in enumerate(((dwt, BLUE, 'DWT'), (sc, ORANGE, 'osiloskop'))):
        bw = max(3, 520 * v / mx)
        yy = y + j * 22
        s += f'<rect x="215" y="{yy}" width="{bw:.0f}" height="18" rx="3" fill="{col}"/>'
        s += f'<text x="{215 + bw + 8:.0f}" y="{yy + 14}" font-size="12.5" fill="{INK}">{str(v).replace(".", ",")} µs ({lab})</text>'
    s += (f'<text x="985" y="{y + 26}" text-anchor="end" font-size="14" font-weight="600" fill="{GREEN}">'
          f'%{100 * sc / 20000:.3f}</text>'.replace('.', ','))
s += f'<text x="985" y="52" text-anchor="end" font-size="12" fill="{MUTED}">20 ms bütçenin kullanılan kısmı</text>'
s += (f'<text x="20" y="{H - 12}" font-size="12" fill="{MUTED}">DWT: firmware içi çevrim sayacı (ortalama, µs). '
      f'Osiloskop: Hantek DSO2D10, PE10 +Width. İki yöntem ±0,5 µs içinde uyumlu.</text>')
page('f3_fig2_yurutme_butce', W, H, f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{s}</svg>')

json.dump(renders, open(os.path.join(OUT, 'renders.json'), 'w'), indent=1)
print(len(renders))

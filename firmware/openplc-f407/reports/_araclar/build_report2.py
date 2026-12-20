"""PLC ortak rapor sablonunu icerikle doldurur: paragraflar, n sutunlu tablolar, resimler.

Kullanim: python -I build_report2.py <acilmis_sablon_klasoru> <cikis.docx> <icerik.py>
Icerik dosyasi CONTENT listesini tanimlar: (tur, deger) ciftleri.
  ana, alt, bolum, metin, kaynak : metin ('**kalin**' destekli)
  bilgi                          : [hucre1, hucre2, hucre3] (ust bilgi tablosu)
  tablo                          : (baslik_listesi, satirlar, sutun_genislikleri_dxa)
  resim                          : (png_yolu, genislik_cm)
  aciklama                       : sekil alti yazisi
"""
import os, re, shutil, struct, sys, zipfile
from xml.sax.saxutils import escape

TPL_DIR, OUT, CONTENT_FILE = sys.argv[1], sys.argv[2], sys.argv[3]
doc = open(os.path.join(TPL_DIR, 'word', 'document.xml'), encoding='utf-8').read()
head, body = doc.split('<w:body>')
body, tail = body.rsplit('<w:sectPr>', 1)
tail = '<w:sectPr>' + tail

elems = re.findall(r'<w:tbl>.*?</w:tbl>|<w:p[ >].*?</w:p>', body, re.S)
paras = [e for e in elems if not e.startswith('<w:tbl>')]
tables = [e for e in elems if e.startswith('<w:tbl>')]

def text_of(e):
    return ''.join(re.findall(r'<w:t[^>]*>([^<]*)', e))

def proto(style, contains=''):
    return next(p for p in paras if f'w:val="{style}"' in p and contains in text_of(p))

P = {'ana': proto('PLC-AnaBaslik'), 'alt': proto('PLC-AltBaslik'), 'bosluk': paras[2],
     'bolum': proto('PLC-BolumBasligi'), 'metin': proto('PLC-Metin', '[Bu b'), 'kaynak': proto('PLC-Kaynak')}

def add_after_fonts(rpr, frag):
    # Schema order inside w:rPr: rStyle, rFonts, b, bCs, i, iCs, ...
    m = re.search(r'<w:rFonts[^>]*/>', rpr)
    return rpr[:m.end()] + frag + rpr[m.end():] if m else rpr.replace('<w:rPr>', '<w:rPr>' + frag, 1)

def runs_xml(run_proto, text, italic=False):
    rpr = re.search(r'<w:rPr>.*?</w:rPr>', run_proto, re.S).group(0)
    if italic:
        rpr = add_after_fonts(rpr, '<w:i w:val="1"/><w:iCs w:val="1"/>')
    out = []
    for i, part in enumerate(re.split(r'\*\*', text)):
        if not part:
            continue
        r = rpr
        if i % 2 == 1 and '<w:b ' not in r:
            r = add_after_fonts(r, '<w:b w:val="1"/><w:bCs w:val="1"/>')
        out.append(f'<w:r>{r}<w:t xml:space="preserve">{escape(part)}</w:t></w:r>')
    return ''.join(out)

def strip_ids(x):
    return re.sub(r' w14:paraId="[^"]*"', '', x)

def fill_para(p, text, italic=False, center=False):
    run = re.search(r'<w:r[ >].*?</w:r>', p, re.S).group(0)
    start = strip_ids(p[:p.index(run)])
    if center and '<w:jc ' not in start:
        # w:jc comes after w:spacing/w:ind and before the paragraph-mark w:rPr.
        cut = start.find('<w:rPr>') if '<w:rPr>' in start else start.find('</w:pPr>')
        start = start[:cut] + '<w:jc w:val="center"/>' + start[cut:]
    return start + runs_xml(run, text, italic) + '</w:p>'

def fill_cell(tc, text):
    p = re.search(r'<w:p[ >].*?</w:p>', tc, re.S).group(0)
    return tc.replace(p, fill_para(p, text))

TPL_ROWS = re.findall(r'<w:tr[ >].*?</w:tr>', tables[1], re.S)
TPL_PRE = tables[1][:tables[1].index(TPL_ROWS[0])]

def make_row(tr_proto, cells, widths):
    tcs = re.findall(r'<w:tc>.*?</w:tc>', tr_proto, re.S)
    head_tr = tr_proto[:tr_proto.index(tcs[0])]
    out = []
    for i, (c, w) in enumerate(zip(cells, widths)):
        tc = tcs[0 if i == 0 else 1]
        tc = re.sub(r'<w:tcPr>', f'<w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>', tc, count=1)
        out.append(fill_cell(tc, c))
    return head_tr + ''.join(out) + '</w:tr>'

def table(header, rows, widths):
    grid = ''.join(f'<w:gridCol w:w="{w}"/>' for w in widths)
    pre = re.sub(r'<w:tblGrid>.*</w:tblGrid>', f'<w:tblGrid>{grid}</w:tblGrid>', TPL_PRE, flags=re.S)
    pre = re.sub(r'<w:tblW w:w="[^"]*"', f'<w:tblW w:w="{sum(widths)}"', pre)
    out = [make_row(TPL_ROWS[0], header, widths)]
    for i, r in enumerate(rows):
        out.append(make_row(TPL_ROWS[1 + (i % 2)], r, widths))
    return pre + ''.join(out) + '</w:tbl>'

def info_table(cells):
    trs = re.findall(r'<w:tr[ >].*?</w:tr>', tables[0], re.S)
    pre = tables[0][:tables[0].index(trs[0])]
    tcs = re.findall(r'<w:tc>.*?</w:tc>', trs[1], re.S)
    row = trs[1]
    for tc, c in zip(tcs, cells):
        row = row.replace(tc, fill_cell(tc, c), 1)
    return pre + trs[0] + row + '</w:tbl>'

images = []

def png_size(path):
    with open(path, 'rb') as f:
        h = f.read(24)
    return struct.unpack('>II', h[16:24])

def image_para(path, width_cm):
    idx = len(images) + 1
    rid = f'rIdImg{idx}'
    images.append((rid, f'image{idx}.png', path))
    pw, ph = png_size(path)
    cx = int(width_cm * 360000)
    cy = int(cx * ph / pw)
    return ('<w:p><w:pPr><w:spacing w:before="120" w:after="40"/><w:jc w:val="center"/></w:pPr><w:r><w:drawing>'
            f'<wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
            f'<wp:docPr id="{100 + idx}" name="Sekil {idx}"/>'
            '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:pic><pic:nvPicPr><pic:cNvPr id="{100 + idx}" name="image{idx}.png"/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic>'
            '</a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>')

ns = {}
exec(open(CONTENT_FILE, encoding='utf-8').read(), ns)
parts = []
for kind, val in ns['CONTENT']:
    if kind == 'tablo':
        parts.append(table(*val))
    elif kind == 'bilgi':
        parts.append(info_table(val))
    elif kind == 'resim':
        parts.append(image_para(*val))
    elif kind == 'aciklama':
        parts.append(fill_para(P['kaynak'], val, italic=True, center=True))
    elif kind == 'sayfa':
        parts.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
    else:
        parts.append(fill_para(P[kind], val))

work = OUT + '.d'
if os.path.exists(work):
    shutil.rmtree(work)
shutil.copytree(TPL_DIR, work)
for f in os.listdir(os.path.join(work, 'word')):
    if f.endswith('.txt'):
        os.remove(os.path.join(work, 'word', f))
open(os.path.join(work, 'word', 'document.xml'), 'w', encoding='utf-8').write(head + '<w:body>' + ''.join(parts) + tail)
os.makedirs(os.path.join(work, 'word', 'media'), exist_ok=True)
rels_p = os.path.join(work, 'word', '_rels', 'document.xml.rels')
rels = open(rels_p, encoding='utf-8').read()
add = ''.join(f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
              f'Target="media/{name}"/>' for rid, name, _ in images)
open(rels_p, 'w', encoding='utf-8').write(rels.replace('</Relationships>', add + '</Relationships>'))
for _, name, src in images:
    shutil.copy(src, os.path.join(work, 'word', 'media', name))
ct_p = os.path.join(work, '[Content_Types].xml')
ct = open(ct_p, encoding='utf-8').read()
if 'Extension="png"' not in ct:
    ct = ct.replace('<Default ', '<Default Extension="png" ContentType="image/png"/><Default ', 1)
open(ct_p, 'w', encoding='utf-8').write(ct)
core = os.path.join(work, 'docProps', 'core.xml')
core_xml = open(core, encoding='utf-8').read()
open(core, 'w', encoding='utf-8', newline='').write(re.sub(r'<dc:title>.*?</dc:title>', '', core_xml))
if os.path.exists(OUT):
    os.remove(OUT)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    names = ['[Content_Types].xml'] + [os.path.relpath(os.path.join(d, f), work).replace(os.sep, '/')
                                       for d, _, fs in os.walk(work) for f in fs]
    for n in dict.fromkeys(names):
        z.write(os.path.join(work, n), n)
shutil.rmtree(work)
print('ok', OUT, len(images), 'resim')

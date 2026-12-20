"""PLC ortak rapor sablonunu icerikle doldurur: paragraflar, n sutunlu tablolar, resimler.

build_report2.py'ye ek olarak: alt bolum basligi, vurgu kutusu, madde, sayfa numarali altbilgi,
tekrarlanan tablo basligi, okunur tablo yazisi ve resmi aciklamasiyla ayni sayfada tutma.

Kullanim: python -I build_report3.py <acilmis_sablon_klasoru> <cikis.docx> <icerik.py>
Icerik dosyasi CONTENT listesini tanimlar: (tur, deger) ciftleri.
  ana, alt, bolum, metin, kaynak : metin ('**kalin**' destekli)
  bilgi                          : [hucre1, hucre2, hucre3] (ust bilgi tablosu)
  tablo                          : (baslik_listesi, satirlar, sutun_genislikleri_dxa)
  resim                          : (png_yolu, genislik_cm)
  aciklama                       : sekil alti yazisi
  altbolum                       : alt bolum basligi (bolum stilinden kucuk)
  vurgu                          : golgeli, kenarlikli vurgu paragrafi
  madde                          : asili girintili madde
  tablo_aciklama                 : tablo ustu yazisi (tabloyla ayni sayfada)
Icerik dosyasi istege bagli FOOTER_TEXT tanimlayabilir (altbilgi sol metni).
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

def readable(x):
    x = x.replace('<w:sz w:val="15"/><w:szCs w:val="15"/>', '<w:sz w:val="18"/><w:szCs w:val="18"/>')
    x = x.replace('<w:top w:w="0.0" w:type="dxa"/>', '<w:top w:w="10" w:type="dxa"/>')
    return x.replace('<w:bottom w:w="0.0" w:type="dxa"/>', '<w:bottom w:w="10" w:type="dxa"/>')


tables[0] = readable(tables[0])
tables[1] = readable(tables[1])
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
    out = [make_row(TPL_ROWS[0], header, widths).replace('<w:tblHeader w:val="0"/>', '<w:tblHeader w:val="1"/>')]
    for i, r in enumerate(rows):
        out.append(make_row(TPL_ROWS[1 + (i % 2)], r, widths))
    if len(rows) <= 3:
        # Kisa tablolar sayfa arasinda bolunmesin: son satir disindaki hucre paragraflari bir sonrakine bagli.
        out[:-1] = [row.replace('<w:pPr>', '<w:pPr><w:keepNext/>') for row in out[:-1]]
    return pre + ''.join(out).replace('<w:cantSplit w:val="0"/>', '<w:cantSplit w:val="1"/>') + '</w:tbl>'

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
    return ('<w:p><w:pPr><w:keepNext/><w:spacing w:before="120" w:after="40"/><w:jc w:val="center"/></w:pPr><w:r><w:drawing>'
            f'<wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
            f'<wp:docPr id="{100 + idx}" name="Sekil {idx}"/>'
            '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:pic><pic:nvPicPr><pic:cNvPr id="{100 + idx}" name="image{idx}.png"/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic>'
            '</a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>')

def sized(p, half_points):
    """Paragraftaki tum yazi boyutlarini degistirir; boyut tanimsiz kosulara ekler."""
    p = re.sub(r'<w:sz w:val="\d+"/>', f'<w:sz w:val="{half_points}"/>', p)
    p = re.sub(r'<w:szCs w:val="\d+"/>', f'<w:szCs w:val="{half_points}"/>', p)
    return re.sub(r'(<w:r><w:rPr>(?:(?!</w:rPr>).)*?)</w:rPr>',
                  lambda m: m.group(0) if '<w:sz ' in m.group(1)
                  else m.group(1) + f'<w:sz w:val="{half_points}"/><w:szCs w:val="{half_points}"/></w:rPr>', p, flags=re.S)


def ppr_insert(p, frag):
    """w:pStyle'dan hemen sonra paragraf ozelligi ekler (sema sirasi: keepNext, pBdr, shd, tabs, spacing, ind).

    Ayni adli mevcut ozellikler once silinir; aksi halde pPr icinde tekrar eden oge olusur.
    """
    ppr, rest = p.split('</w:pPr>', 1)
    for tag in set(re.findall(r'<w:(\w+)', frag)) & {'keepNext', 'pBdr', 'shd', 'tabs', 'spacing', 'ind'}:
        ppr = re.sub(rf'<w:{tag}\b[^>]*/>|<w:{tag}\b[^>]*>.*?</w:{tag}>', '', ppr, flags=re.S)
    p = ppr + '</w:pPr>' + rest
    return re.sub(r'(<w:pStyle w:val="[^"]*"/>)', lambda m: m.group(1) + frag, p, count=1)


def subsection(text):
    p = fill_para(P['bolum'], text)
    return sized(ppr_insert(p, '<w:keepNext/><w:spacing w:before="140" w:after="40"/>'), 23)


def callout(text):
    p = fill_para(P['metin'], text)
    b = 'w:sz="6" w:space="4" w:color="365F91"'
    return ppr_insert(p, f'<w:pBdr><w:top w:val="single" {b}/><w:left w:val="single" w:sz="24" w:space="6" w:color="365F91"/>'
                         f'<w:bottom w:val="single" {b}/><w:right w:val="single" {b}/></w:pBdr>'
                         '<w:shd w:val="clear" w:color="auto" w:fill="EAF0F7"/>'
                         '<w:spacing w:before="120" w:after="160"/><w:ind w:left="160" w:right="160"/>')


def bullet(text):
    p = fill_para(P['metin'], '–\t' + text)
    rpr = re.search(r'<w:rPr>.*?</w:rPr>', p.split('</w:pPr>')[-1], re.S).group(0)
    p = p.replace('–\t', f'–</w:t></w:r><w:r>{rpr}<w:tab/></w:r><w:r>{rpr}<w:t xml:space="preserve">', 1)
    return ppr_insert(p, '<w:tabs><w:tab w:val="left" w:pos="425"/></w:tabs><w:spacing w:before="0" w:after="40"/>'
                         '<w:ind w:left="425" w:hanging="283"/>')


BODY_PT2 = 21  # govde yazisi, yarim punto (10,5 pt)
ns = {}
exec(open(CONTENT_FILE, encoding='utf-8').read(), ns)
parts = []
SPACER = '<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="120" w:lineRule="exact"/></w:pPr></w:p>'
prev = None
for kind, val in ns['CONTENT']:
    if prev == 'tablo' and kind == 'metin':
        parts.append(SPACER)
    prev = kind
    if kind == 'tablo':
        parts.append(table(*val))
    elif kind == 'bilgi':
        parts.append(info_table(val))
    elif kind == 'resim':
        parts.append(image_para(*val))
    elif kind == 'aciklama':
        parts.append(fill_para(P['kaynak'], val, italic=True, center=True))
    elif kind == 'tablo_aciklama':
        parts.append(ppr_insert(fill_para(P['kaynak'], val, italic=True), '<w:keepNext/><w:spacing w:before="120" w:after="40"/>'))
    elif kind == 'altbolum':
        parts.append(subsection(val))
    elif kind == 'vurgu':
        parts.append(sized(callout(val), BODY_PT2))
    elif kind == 'madde':
        parts.append(sized(bullet(val), BODY_PT2))
    elif kind == 'ana':
        parts.append(sized(fill_para(P['ana'], val), 38))
    elif kind == 'sayfa':
        parts.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
    else:
        p = fill_para(P[kind], val)
        parts.append(sized(p, BODY_PT2) if kind == 'metin' else p)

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
RUN = '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:color w:val="5B6672"/><w:sz w:val="17"/></w:rPr>'


def field(code):
    return (f'<w:r>{RUN}<w:fldChar w:fldCharType="begin"/></w:r><w:r>{RUN}<w:instrText xml:space="preserve"> {code} </w:instrText></w:r>'
            f'<w:r>{RUN}<w:fldChar w:fldCharType="separate"/></w:r><w:r>{RUN}<w:t>1</w:t></w:r><w:r>{RUN}<w:fldChar w:fldCharType="end"/></w:r>')


FOOTER = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
          '<w:p><w:pPr><w:pBdr><w:top w:val="single" w:sz="4" w:space="4" w:color="C9D3DF"/></w:pBdr>'
          '<w:tabs><w:tab w:val="right" w:pos="9025"/></w:tabs></w:pPr>'
          f'<w:r>{RUN}<w:t xml:space="preserve">{escape(ns.get("FOOTER_TEXT", ""))}</w:t></w:r>'
          f'<w:r>{RUN}<w:tab/><w:t xml:space="preserve">Sayfa </w:t></w:r>{field("PAGE")}'
          f'<w:r>{RUN}<w:t xml:space="preserve"> / </w:t></w:r>{field("NUMPAGES")}</w:p></w:ftr>')
open(os.path.join(work, 'word', 'footer1.xml'), 'w', encoding='utf-8').write(FOOTER)
rels = open(rels_p, encoding='utf-8').read()
open(rels_p, 'w', encoding='utf-8').write(rels.replace(
    '</Relationships>', '<Relationship Id="rIdFtr1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" '
                        'Target="footer1.xml"/></Relationships>'))
doc_p = os.path.join(work, 'word', 'document.xml')
d = open(doc_p, encoding='utf-8').read()
open(doc_p, 'w', encoding='utf-8').write(d.replace('<w:sectPr>', '<w:sectPr><w:footerReference w:type="default" r:id="rIdFtr1"/>', 1))
ct_p = os.path.join(work, '[Content_Types].xml')
ct = open(ct_p, encoding='utf-8').read()
if 'Extension="png"' not in ct:
    ct = ct.replace('<Default ', '<Default Extension="png" ContentType="image/png"/><Default ', 1)
ct = ct.replace('</Types>', '<Override PartName="/word/footer1.xml" ContentType='
                            '"application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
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

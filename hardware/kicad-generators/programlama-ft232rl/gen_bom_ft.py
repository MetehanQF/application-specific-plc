import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

OUT = sys.argv[1]
D = 'https://www.direnc.net/'
G = 'https://gorsuelektronik.com/'
DATE = '01.12.2026'
KDV = 1.20  # Görsü fiyatları '+ KDV' yazılı; KDV dahil yapmak için

# (refs, value, description, package, qty, unit TL or None, supplier, url, status, note)
SECTIONS = [
    ('1) MINI USB – FT232RL (FTDI DS_FT232R v2.10, Şekil 6.2 Self Powered)', [
        ('J301', 'Mini USB-B SMD şase', 'Program yükleme portu', 'SMD', 1, 6.26, 'Görsü', G + 'mini-usb-b-smd-sase',
         'Stokta', "direnc.net'teki MS068 tükendi."),
        ('U301', 'FT232RL-REEL', 'USB-UART dönüştürücü (VCC = +5V, VCCIO = +3V3)', 'SSOP-28', 1, 448.61, 'Görsü',
         G + 'ft232rl-reel-ssop-28-usb-entegresi', 'Kontrol',
         "Görsü'de 'Stok: Var', marka FTDI; sayfada 'orijinal' ibaresi yok. Sahte FT232RL'ler FTDI sürücüsünde "
         "çalışmayabilir, faturalı/yetkili kaynaktan alınmalı. SSOP-28 (0,65 mm) elle lehimi CH340G'den zor."),
        ('R302', '4,7 kΩ', 'RESET# bölücü (VBUS tarafı)', '0603', 1, 0.09, 'direnc.net',
         D + '4k7-5-110w-s-603-smd-direnc-5000-adet', 'Stokta', None),
        ('R303', '10 kΩ', 'RESET# bölücü (GND tarafı)', '0603', 1, 0.09, 'direnc.net',
         D + '10k-5-110w-s-603-smd-direnc-5000-adet', 'Stokta', None),
        ('C302, C303, C305, C306', '100 nF 50 V', 'VCC (2), 3V3OUT, VCCIO dekuplajı', '0603', 4, 0.27, 'direnc.net',
         D + '100nf-50v-603-smd-kondansator', 'Stokta', None),
        ('C304', '4,7 µF 10 V X5R', 'VCC dekuplajı', '0603', 1, 1.07, 'direnc.net',
         D + '47uf-63v-10-x5r-603-smd-kondansator', 'Stokta', 'Sayfadaki gerilim (10 V / 6,3 V) siparişte kontrol edilmeli.'),
        ('R301', '1 MΩ', 'USB kalkanı – GND', '0603', 1, 0.07, 'direnc.net',
         D + '1m-5-110w-s-603-smd-direnc-5000-adet', 'Stokta', None),
        ('C301', '4,7 nF 50 V', 'USB kalkanı – GND', '1206', 1, 1.23, 'direnc.net',
         D + '4-7nf-50v-x7r-1206-smd-kondansator', 'Stokta', None),
        ('D301', 'SMAJ5.0A', 'VBUS TVS', 'SMA', 1, 5.61, 'direnc.net', D + 'smaj50a-e3-61t-smd-transil-diyot',
         'Stokta', None),
        ('D302, D303', 'BAV99W', 'D+ / D− ESD kenetleme', 'SOT-323', 2, 1.41, 'direnc.net',
         D + 'bav99w-150ma-100v-smd-diyot-sot323', 'Stokta', None),
    ]),
    ('2) RS-232 – MAX3232 (FX3U RS-232 bloğu, kanal 2)', [
        ('U302', 'MAX3232CSE+T', 'RS-232 alıcı-verici (3,3 V)', 'SOIC-16', 1, 17.14, 'direnc.net',
         D + 'max3232cset-maxim-soic16-smd-rs-seri-protokol-entegresi', 'Stokta', None),
        ('J302', 'DB9 dişi 90°', 'RS-232 konnektörü', 'PCB, 90°', 1, 11.02, 'direnc.net', D + 'dsub-9lu-90c-disi',
         'Stokta', None),
        ('R306, R307', '100 Ω', 'DB9 TX/RX seri direnç', '0603', 2, 0.07, 'direnc.net',
         D + '100r-5-110w-s-603-smd-direnc-5000-adet', 'Stokta', None),
        ('D304, D305', 'P4SMAJ15CA (SMAJ18CA yerine)', 'DB9 TX/RX TVS, çift yönlü', 'SMA', 2, 4.64, 'direnc.net',
         D + 'p4smaj15ca-400w-15v-smd-transil-diyot-do214ac', 'Muadil',
         "SMAJ18CA direnc.net'te tükendi, Görsü'de yok. Şemada P4SMAJ15CA yapıldı (aynı SMA kılıf, 15 V). "
         "Tam 18 V isteniyorsa SMBJ18CA (Görsü, 15,11 TL, SMB kılıf – footprint değişir): "
         + G + "tr-urun-smbj18ca-do-214aa-smb-18v-600w-tvs-diyot"),
        ('C307–C311', '100 nF 50 V', 'Şarj pompası (C1, C2, V+, V−) + VCC dekuplaj', '0603', 5, 0.27, 'direnc.net',
         D + '100nf-50v-603-smd-kondansator', 'Stokta', None),
        ('C312', '10 µF 10 V X5R', 'MAX3232 VCC', '0603', 1, 4.28, 'direnc.net',
         D + '10uf-63v-10-x5r-603-smd-kondansator', 'Stokta', 'Şemada footprint 0603 yapıldı.'),
        ('R308', '10 kΩ', 'T2IN pull-up', '0603', 1, 0.07, 'direnc.net',
         D + '10k-5-110w-s-603-smd-direnc-5000-adet', 'Stokta', None),
    ]),
    ('3) HAT SEÇİCİ – 74HC4053', [
        ('U303', '74HC4053', '3× SPDT analog anahtar', 'SOIC-16', 1, 13.95, 'direnc.net',
         D + '74hc4053-soic16-smd-multiplexer-demultiplexer-entegresi', 'Stokta',
         'Görsü alternatifi: ' + G + 'mc74hc4053dr2-soic-16-anahtarlama-entegresi'),
        ('SW301', 'SS-12D11 SPDT kaydırmalı', 'USB / RS-232 seçimi', 'THT', 1, 8.42, 'direnc.net',
         D + 'ss-12d11-3-pin-spdt-mini-on-off-switch', 'Kılıf farkı',
         'Şemada footprint CK OS102011MS2Q kaldı: SS-12D11 için KiCad footprinti yok ve satıcı sayfasında ölçü yok. '
         'Parçanın pin aralığı ölçülüp footprint çizilmeli.'),
        ('C313', '100 nF 50 V', '74HC4053 dekuplaj', '0603', 1, 0.27, 'direnc.net',
         D + '100nf-50v-603-smd-kondansator', 'Stokta', None),
        ('R309–R311', '10 kΩ', 'PA10 / PL_RXD pull-up, SEL pull-down', '0603', 3, 0.07, 'direnc.net',
         D + '10k-5-110w-s-603-smd-direnc-5000-adet', 'Stokta', None),
    ]),
    ('4) BOOT / RESET – DTR#/RTS# otomatik yükleme (CZ "tek tuş yükleme")', [
        ('Q301', 'S8050 (J3Y)', 'NPN – reset sürücü', 'SOT-23', 1, 4.49, 'Görsü',
         G + 'tr-urun-s8050-smd-j3y-sot-23-05a-25v-03w-npn-transistor', 'Stokta',
         "direnc.net'te yalnız TO-92. Muadil: MMBT3904 (direnc.net 1,15 TL civarı) – SOT-23 pin dizilişi aynı (B-E-C)."),
        ('Q302', 'S8550 (2TY)', 'PNP – BOOT0 sürücü', 'SOT-23', 1, 4.49, 'Görsü',
         G + 'tr-urun-s8550-smd-2ty-sot-23-05a-25v-03w-pnp-transistor', 'Stokta',
         "Muadil: MMBT3906 (direnc.net) – SOT-23 pin dizilişi aynı."),
        ('D306', '1N4148W', 'NRST yalıtım diyotu', 'SOD-123', 1, 0.39, 'direnc.net',
         D + '1n4148w-ht-smd-hottech-diyot', 'Stokta', None),
        ('R312, R314, R315, R318', '10 kΩ', 'DTR/RTS pull-up, Q301 kolektör, BOOT0 pull-down', '0603', 4, 0.07,
         'direnc.net', D + '10k-5-110w-s-603-smd-direnc-5000-adet', 'Stokta', None),
        ('R313, R316, R317, R319', '1 kΩ', 'Baz ve BOOT0 seri dirençleri', '0603', 4, 0.07, 'direnc.net',
         D + '1k-5-110w-s-603-smd-direnc-5000-adet', 'Stokta', None),
        ('C314', '100 nF 50 V', 'NRST filtre', '0603', 1, 0.27, 'direnc.net', D + '100nf-50v-603-smd-kondansator',
         'Stokta', None),
        ('SW302, SW303', '6×6 SMD tact buton', 'BOOT / RESET', 'SMD 6×6', 2, 1.01, 'direnc.net',
         D + '6x6-31mm-smd-buton-5bacak', 'Kontrol',
         "Şemada footprint 6×6 SMD (PTS645, 4 ped) yapıldı. Ürün 5 bacaklı; 5. bacağın işlevi satıcı sayfasında yok, "
         "parça elde ölçülerek kontrol edilmeli."),
    ]),
    ('5) SWD + BOOT1', [
        ('J303', '1×5 erkek header (1×40 kesilerek)', 'ST-LINK / SWD', '2,54 mm', 1, 4.28, 'direnc.net',
         D + '1x40-12mm-erkek-header-1', 'Stokta', None),
        ('R320', '10 kΩ', 'BOOT1 (PB2) pull-down', '0603', 1, 0.07, 'direnc.net',
         D + '10k-5-110w-s-603-smd-direnc-5000-adet', 'Stokta', None),
    ]),
]

HDR = ['No', 'Referans', 'Değer / Parça', 'Açıklama', 'Kılıf', 'Adet', 'Birim fiyat (TL, KDV dahil)', 'Toplam (TL)',
       'Tedarikçi', 'Ürün linki', 'Durum', 'Not']
thin = Side(style='thin', color='BFBFBF')
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
F_TITLE = Font(bold=True, size=14, color='1F3864')
F_HDR = Font(bold=True, color='FFFFFF')
FILL_HDR = PatternFill('solid', fgColor='1F3864')
FILL_SEC = PatternFill('solid', fgColor='D9E1F2')
FILL_WARN = PatternFill('solid', fgColor='FCE4D6')
FILL_BAD = PatternFill('solid', fgColor='F8CBAD')
F_LINK = Font(color='0563C1', underline='single')
F_PRICE = Font(color='0000FF')
WRAP = Alignment(wrap_text=True, vertical='top')

wb = Workbook()
ws = wb.active
ws.title = 'BOM'
ws['A1'] = 'Programlama Devresi – FT232RL Alternatifi – Malzeme Listesi (BOM)'
ws['A1'].font = F_TITLE
ws['A2'] = (f'PLC_Programlama_FT232RL.kicad_sch  |  Mini USB (FT232RL) + RS-232 (MAX3232) → 74HC4053 → USART1, '
            f'otomatik BOOT/RESET, SWD  |  Rev v2-FT  |  Stok kontrolü: {DATE}')
ws.merge_cells('A1:L1')
ws.merge_cells('A2:L2')
r = 4
for c, h in enumerate(HDR, 1):
    cell = ws.cell(r, c, h)
    cell.font, cell.fill, cell.border, cell.alignment = F_HDR, FILL_HDR, BORDER, WRAP
r += 1
first = r
n = 0
sec_ranges = []
for title, rows in SECTIONS:
    ws.cell(r, 1, title).font = Font(bold=True)
    for c in range(1, 13):
        ws.cell(r, c).fill = FILL_SEC
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=12)
    r += 1
    s0 = r
    for refs, val, desc, pkg, qty, price, sup, url, status, note in rows:
        n += 1
        if sup == 'Görsü' and price is not None:
            price = round(price * KDV, 2)
        vals = [n, refs, val, desc, pkg, qty, price, f'=F{r}*G{r}' if price is not None else None, sup, 'Ürüne git ↗',
                status, note]
        for c, v in enumerate(vals, 1):
            cell = ws.cell(r, c, v)
            cell.border, cell.alignment = BORDER, WRAP
        ws.cell(r, 7).font = F_PRICE
        ws.cell(r, 7).number_format = '0.00'
        ws.cell(r, 8).number_format = '0.00'
        ws.cell(r, 10).hyperlink = url
        ws.cell(r, 10).font = F_LINK
        if status != 'Stokta':
            fill = FILL_BAD if status == 'Doğrulanamadı' else FILL_WARN
            for c in range(1, 13):
                ws.cell(r, c).fill = fill
        r += 1
    sec_ranges.append((title, s0, r - 1))
last = r - 1
r += 1
ws.cell(r, 7, 'GENEL TOPLAM').font = Font(bold=True)
ws.cell(r, 8, f'=SUM(H{first}:H{last})').font = Font(bold=True)
ws.cell(r, 8).number_format = '0.00'
r += 2
notes = [
    'Notlar',
    f'• Stok ve fiyatlar {DATE} tarihinde ürün sayfalarından (schema.org Product verisi) okundu; sipariş öncesi tekrar kontrol edilmeli.',
    '• Görsü fiyatları sitede "+ KDV" yazılı; bu listede %20 KDV eklenerek KDV dahil yazıldı.',
    '• Turuncu satırlar: muadil ya da footprinti elde kontrol edilmesi gereken parça.',
    '• 0603 pasiflerde direnc.net minimum sipariş miktarı olabilir; birim fiyatlar tek adet fiyatıdır.',
    '• PLC_MCU sayfasından J201 (ARM 10-pin SWD) ve R201 (BOOT1 10 kΩ) çıkarıldı; görevlerini J303 ve R320 üstlendi. MCU BOM\'undan düşülmeli.',
]
for i, t in enumerate(notes):
    ws.cell(r + i, 1, t).font = Font(bold=(i == 0))
    ws.merge_cells(start_row=r + i, start_column=1, end_row=r + i, end_column=12)
for col, w in zip('ABCDEFGHIJKL', (5, 20, 26, 34, 12, 7, 12, 11, 20, 13, 13, 70)):
    ws.column_dimensions[col].width = w
ws.freeze_panes = 'A5'

ws2 = wb.create_sheet('Seçimler')
ws2['A1'] = 'Parça Seçimleri ve Bulunamayanlar'
ws2['A1'].font = F_TITLE
ws2['A2'] = f'Kaynak taraması: direnc.net, Görsü, Robotistan, Özdisan ({DATE})'
rows2 = [
    ('İhtiyaç', 'Türkiye durumu', 'Seçilen', 'Neden', 'Link'),
    ('USB-UART (PL2303HX)', "direnc.net / Görsü / Robotistan: yalnız modül ve kablo. Özdisan sayfası otomatik "
     "erişime kapalı (403); arama özetinde HX-LF stok 0.", 'Ana şemada CH340G; bu alternatifte FT232RL (Görsü, 448,61 TL + KDV, stokta)',
     'Hoca önerisi: FTDI. Datasheet Şekil 6.2 (self powered) birebir; DTR#/RTS# aynı aktif-düşük, otomatik boot devresi değişmez. Fiyat farkı için ilk sayfaya bakın.', G + 'ft232rl-reel-ssop-28-usb-entegresi'),
    ('SMAJ18CA', "direnc.net'te tükendi, Görsü'de yok", 'P4SMAJ15CA (SMA)', 'Footprint aynı kalır',
     D + 'p4smaj15ca-400w-15v-smd-transil-diyot-do214ac'),
    ('S8050 / S8550 SOT-23', "direnc.net'te yalnız TO-92; Görsü'de SMD stokta", 'Görsü S8050/S8550 SMD',
     'CZ referansıyla aynı parça', G + 'tr-urun-s8050-smd-j3y-sot-23-05a-25v-03w-npn-transistor'),
    ('Mini USB-B', "direnc.net MS068 tükendi", 'Görsü Mini USB-B SMD şase', 'Stokta', G + 'mini-usb-b-smd-sase'),
    ('4,7 nF / 10 µF 0603', '4,7 nF 0603 yok (yalnız 1206); 10 µF 0603 stokta',
     '1206 / 0603', 'Şemada footprintler güncellendi', D + '603-kilif-smd-kondansatorler'),
    ('Mini SMD tact buton', 'direnc.net tükendi', '6×6 SMD buton', 'Şemada PTS645 footprint; 5. bacak kontrol edilmeli',
     D + '6x6-31mm-smd-buton-5bacak'),
]
for i, row in enumerate(rows2):
    for c, v in enumerate(row, 1):
        cell = ws2.cell(4 + i, c, v if c < 5 or i == 0 else 'Link ↗')
        cell.border, cell.alignment = BORDER, WRAP
        if i == 0:
            cell.font, cell.fill = F_HDR, FILL_HDR
        elif c == 5:
            cell.hyperlink, cell.font = v, F_LINK
for col, w in zip('ABCDE', (26, 50, 32, 50, 10)):
    ws2.column_dimensions[col].width = w

# ---------------------------------------------------------------- CH340G vs FT232RL comparison (block 1 only)
ws3 = wb.create_sheet('CH340G vs FT232RL', 0)
ws3['A1'] = 'USB-UART Seçimi: CH340G (ana şema) – FT232RL (alternatif)'
ws3['A1'].font = F_TITLE
ws3['A2'] = (f'Yalnız 1. blok (Mini USB + USB-UART) farklıdır; RS-232, seçici, otomatik boot ve SWD blokları aynıdır. '
             f'Fiyatlar KDV dahil, {DATE}. Görsü fiyatlarına %20 KDV eklendi.')
ws3.merge_cells('A1:F1')
ws3.merge_cells('A2:F2')
CMP = [
    # (part, CH340G qty, FT232RL qty, unit TL KDV dahil)
    ('Mini USB-B SMD şase (Görsü)', 1, 1, round(6.26 * KDV, 2)),
    ('CH340G SOIC-16 (Görsü)', 1, 0, round(75.61 * KDV, 2)),
    ('FT232RL-REEL SSOP-28 (Görsü)', 0, 1, round(448.61 * KDV, 2)),
    ('12 MHz kristal HC-49S', 1, 0, 4.59),
    ('22 pF 0603', 2, 0, 0.49),
    ('100 nF 0603', 2, 4, 0.27),
    ('4,7 µF 0603', 0, 1, 1.07),
    ('4,7 kΩ + 10 kΩ 0603 (RESET# bölücü)', 0, 2, 0.09),
    ('1 MΩ + 4,7 nF (kalkan)', 1, 1, 0.07 + 1.23),
    ('SMAJ5.0A + 2× BAV99W (ESD)', 1, 1, 5.61 + 2 * 1.41),
]
hdr = ['Parça', 'CH340G adet', 'FT232RL adet', 'Birim (TL)', 'CH340G toplam', 'FT232RL toplam']
for c, h in enumerate(hdr, 1):
    cell = ws3.cell(4, c, h)
    cell.font, cell.fill, cell.border, cell.alignment = F_HDR, FILL_HDR, BORDER, WRAP
for i, (name, q1, q2, unit) in enumerate(CMP):
    rr = 5 + i
    for c, v in enumerate([name, q1, q2, unit, f'=B{rr}*D{rr}', f'=C{rr}*D{rr}'], 1):
        cell = ws3.cell(rr, c, v)
        cell.border, cell.alignment = BORDER, WRAP
        if c >= 4:
            cell.number_format = '0.00'
end = 5 + len(CMP) - 1
rt = end + 1
ws3.cell(rt, 1, 'BLOK 1 TOPLAM (kart başına)').font = Font(bold=True)
ws3.cell(rt, 5, f'=SUM(E5:E{end})').font = Font(bold=True)
ws3.cell(rt, 6, f'=SUM(F5:F{end})').font = Font(bold=True)
ws3.cell(rt + 1, 1, 'Fark (FT232RL − CH340G)').font = Font(bold=True)
ws3.cell(rt + 1, 6, f'=F{rt}-E{rt}').font = Font(bold=True, color='C00000')
for c in (5, 6):
    ws3.cell(rt, c).number_format = '0.00'
ws3.cell(rt + 1, 6).number_format = '0.00'

feats = [
    ('Özellik', 'CH340G (ana şema)', 'FT232RL (alternatif)'),
    ('Üretici', 'WCH (Çin)', 'FTDI (İngiltere)'),
    ('Kristal', '12 MHz + 2× 22 pF gerekir', 'Gerekmez (dahili osilatör)'),
    ('Besleme', '+3V3 (V3 = VCC)', 'VCC = +5V (dahili osilatörle 4,0–5,25 V şart), VCCIO = +3V3'),
    ('USB algılama', 'Gerekmez', 'RESET# = VBUS 4k7/10k bölücü (self powered kuralı)'),
    ('Kılıf / lehim', 'SOIC-16, 1,27 mm – elle kolay', 'SSOP-28, 0,65 mm – elle daha zor'),
    ('DTR# / RTS#', 'Aktif-düşük', 'Aktif-düşük – otomatik boot devresi aynen çalışır'),
    ('Sürücü', 'Windows 10/11 çoğunlukla otomatik (WCH)', 'Windows Update VCP sürücüsü (FTDI)'),
    ('Risk', 'Klon sorunu yok, ucuz', 'Sahte çip piyasada yaygın; sahte çip FTDI sürücüsünde çalışmayabilir'),
    ('Referans', 'WCH CH340 datasheet + CZ MINI STM32', 'FTDI DS_FT232R v2.10 Şekil 6.2'),
    ('Türkiye', 'Görsü, stokta', 'Görsü, stokta (orijinallik yazmıyor)'),
]
r0 = rt + 4
for i, row in enumerate(feats):
    for c, v in enumerate(row, 1):
        cell = ws3.cell(r0 + i, c if c == 1 else (2 if c == 2 else 4), v)
        cell.border, cell.alignment = BORDER, WRAP
        if i == 0:
            cell.font, cell.fill = F_HDR, FILL_HDR
    ws3.merge_cells(start_row=r0 + i, start_column=2, end_row=r0 + i, end_column=3)
    ws3.merge_cells(start_row=r0 + i, start_column=4, end_row=r0 + i, end_column=6)
for col, w in zip('ABCDEF', (38, 14, 22, 18, 16, 30)):
    ws3.column_dimensions[col].width = w
wb.active = 0

wb.save(OUT)
print('saved', OUT, n, 'rows')

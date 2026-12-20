import json
import os
import sys
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sexp  # noqa: E402
from sexp import Sym as S  # noqa: E402

LIB = 'C:/Program Files/KiCad/10.0/share/kicad/symbols/'
OUT = sys.argv[1]
PROJECT = 'PLC_Ethernet'
ROOT_UUID = str(uuid.uuid5(uuid.NAMESPACE_URL, 'plc-eth-root'))
_n = [0]


def uid():
    _n[0] += 1
    return str(uuid.uuid5(uuid.NAMESPACE_URL, f'plc-eth-{_n[0]}'))


def g(v):
    return round(v, 4)


def font(size=1.27, bold=False):
    f = [S('font'), [S('size'), size, size]]
    if bold:
        f.append([S('bold'), S('yes')])
    return f


os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- schematic model
lib_syms = {}
items = []
other = []


def libsym(lib, name):
    key = f'{lib}:{name}'
    if key not in lib_syms:
        lib_syms[key] = sexp.lib_symbol(LIB + lib + '.kicad_sym', lib, name)
    return lib_syms[key]


def xform(px, py, rot):
    a, b = px, -py
    for _ in range((rot // 90) % 4):
        a, b = b, -a
    return a, b


OUTWARD = {0: (-1, 0), 90: (0, -1), 180: (1, 0), 270: (0, 1)}


class Part:
    def __init__(self, lib, name, ref, value, x, y, rot=0, footprint=None, fields=None):
        self.sym = libsym(lib, name)
        self.lib_id = f'{lib}:{name}'
        self.ref, self.value, self.x, self.y, self.rot = ref, value, x, y, rot
        self.footprint = footprint
        self.fields = fields or {}
        self.pins = {}
        self.dirs = {}
        for nb, nm, px, py, ang, typ in sexp.pins(self.sym):
            dx, dy = xform(px, py, rot)
            vx, vy = xform(*OUTWARD[ang], rot)
            self.pins.setdefault(nb, (g(x + dx), g(y + dy)))
            self.dirs.setdefault(nb, (round(vx), round(vy)))
        self.ref_at = None
        self.val_at = None
        self.hide_val = False
        items.append(self)

    def p(self, key):
        return self.pins[key]

    def emit(self):
        props = {pr[1]: pr[2] for pr in sexp.find(self.sym, 'property')}
        props['Reference'] = self.ref
        props['Value'] = self.value
        if self.footprint is not None:
            props['Footprint'] = self.footprint
        props.update(self.fields)
        ref_at = self.ref_at or (self.x + 2.54, self.y - 1.27, 'left')
        val_at = self.val_at or (self.x + 2.54, self.y + 1.27, 'left')
        node = [S('symbol'), [S('lib_id'), self.lib_id], [S('at'), self.x, self.y, self.rot], [S('unit'), 1],
                [S('body_style'), 1], [S('exclude_from_sim'), S('no')], [S('in_bom'), S('yes')],
                [S('on_board'), S('yes')], [S('in_pos_files'), S('yes')], [S('dnp'), S('no')], [S('uuid'), uid()]]
        for k, v in props.items():
            if k == 'Reference':
                at, just, hide = ref_at, ref_at[2], self.ref.startswith('#')
            elif k == 'Value':
                at, just, hide = val_at, val_at[2], self.hide_val
            else:
                at, just, hide = (self.x, self.y, None), None, True
            eff = [S('effects'), font()]
            if just:
                eff.append([S('justify'), S(just)])
            pr = [S('property'), k, v, [S('at'), at[0], at[1], 0]]
            if hide:
                pr.append([S('hide'), S('yes')])
            pr += [[S('show_name'), S('no')], [S('do_not_autoplace'), S('no')], eff]
            node.append(pr)
        seen = set()
        for nb, *_ in sexp.pins(self.sym):
            if nb not in seen:
                seen.add(nb)
                node.append([S('pin'), nb, [S('uuid'), uid()]])
        node.append([S('instances'), [S('project'), PROJECT,
                                      [S('path'), '/' + ROOT_UUID, [S('reference'), self.ref], [S('unit'), 1]]]])
        return node


def wire(*pts):
    for a, b in zip(pts, pts[1:]):
        other.append([S('wire'), [S('pts'), [S('xy'), a[0], a[1]], [S('xy'), b[0], b[1]]],
                      [S('stroke'), [S('width'), 0], [S('type'), S('default')]], [S('uuid'), uid()]])


def junction(p):
    other.append([S('junction'), [S('at'), p[0], p[1]], [S('diameter'), 0], [S('color'), 0, 0, 0, 0],
                  [S('uuid'), uid()]])


def nc(p):
    other.append([S('no_connect'), [S('at'), p[0], p[1]], [S('uuid'), uid()]])


ROT_OF = {(1, 0): 0, (-1, 0): 180, (0, -1): 90, (0, 1): 270}
JUST = {0: 'left', 90: 'left', 180: 'right', 270: 'right'}
net_use = {}


def label(name, p, rot):
    net_use[name] = net_use.get(name, 0) + 1
    other.append([S('label'), name, [S('at'), p[0], p[1], rot], [S('fields_autoplaced'), S('yes')],
                  [S('effects'), font(), [S('justify'), S(JUST[rot]), S('bottom')]], [S('uuid'), uid()]])


def glabel(name, p, rot, shape):
    net_use[name] = net_use.get(name, 0) + 1
    other.append([S('global_label'), name, [S('shape'), S(shape)], [S('at'), p[0], p[1], rot],
                  [S('fields_autoplaced'), S('yes')], [S('effects'), font(), [S('justify'), S(JUST[rot])]],
                  [S('uuid'), uid()],
                  [S('property'), 'Intersheetrefs', '${INTERSHEET_REFS}', [S('at'), p[0], p[1], 0],
                   [S('hide'), S('yes')], [S('show_name'), S('no')], [S('do_not_autoplace'), S('no')],
                   [S('effects'), font(), [S('justify'), S(JUST[rot])]]]])


def text(s, p, size=1.27, bold=False):
    other.append([S('text'), s, [S('exclude_from_sim'), S('no')], [S('at'), p[0], p[1], 0],
                  [S('effects'), font(size, bold), [S('justify'), S('left'), S('top')]], [S('uuid'), uid()]])


def block(p1, p2, title):
    other.append([S('rectangle'), [S('start'), p1[0], p1[1]], [S('end'), p2[0], p2[1]],
                  [S('stroke'), [S('width'), 0], [S('type'), S('dash')]], [S('fill'), [S('type'), S('none')]],
                  [S('uuid'), uid()]])
    text(title, (g(p1[0] + 2.54), g(p1[1] + 2.54)), 1.5, True)


_pwr = [0]
SUPPLY = ('+3V3', 'VBUS', 'PWR_FLAG')


def power(name, p, rot=0):
    _pwr[0] += 1
    pp = Part('power', name, f'#PWR4{_pwr[0]:02d}', name, p[0], p[1], rot)
    up = name in SUPPLY
    body = {0: -1, 180: 1}.get(rot, 0) * (1 if up else -1)
    pp.val_at = (p[0], g(p[1] + body * 3.81), None)
    if rot in (90, 270):
        side = (-1 if rot == 90 else 1) * (1 if up else -1)
        pp.val_at = (g(p[0] + side * 3.81), p[1], 'left' if side > 0 else 'right')
    return pp


GLOBAL = {'ETH_SCK': 'input', 'ETH_MISO': 'output', 'ETH_MOSI': 'input', 'ETH_CS': 'input', 'ETH_INT': 'output',
          'ETH_RST': 'input'}
POWER = ('GND', '+3V3', 'VBUS')


def conn(part, pin, net, stub=2.54):
    """Attach a net to a pin: power symbol, no-connect ('NC') or label on a short stub."""
    p = part.p(pin)
    if net == 'NC':
        nc(p)
        return
    d = part.dirs[pin]
    q = (g(p[0] + d[0] * stub), g(p[1] + d[1] * stub))
    wire(p, q)
    if net in POWER:
        up = net != 'GND'
        want = -1 if up else 1
        if d[0] != 0:
            power(net, q, {(True, 1): 270, (True, -1): 90, (False, 1): 90, (False, -1): 270}[(up, d[0])])
        else:
            power(net, q, 0 if d[1] == want else 180)
    elif net in GLOBAL:
        glabel(net, q, ROT_OF[d], GLOBAL[net])
    else:
        label(net, q, ROT_OF[d])


R_FP = 'Resistor_SMD:R_0603_1608Metric'
C_FP = 'Capacitor_SMD:C_0603_1608Metric'


def two(lib, name, ref, value, x, y, n1, n2, rot=0, fp=None):
    """Two-pin part; rot 0 = vertical (pin 1 top), rot 90 = horizontal (pin 1 left)."""
    pt = Part(lib, name, ref, value, x, y, rot, footprint=fp)
    if rot == 0:
        pt.ref_at = (g(x + 2.54), g(y - 1.27), 'left')
        pt.val_at = (g(x + 2.54), g(y + 1.27), 'left')
    else:
        pt.ref_at = (x, g(y - 2.54), None)
        pt.val_at = (x, g(y + 2.54), None)
    conn(pt, '1', n1)
    conn(pt, '2', n2)
    return pt


def res(ref, value, x, y, n1, n2, rot=0):
    return two('Device', 'R', ref, value, x, y, n1, n2, rot, R_FP)


def cap(ref, value, x, y, n1, n2, rot=0, fp=C_FP):
    return two('Device', 'C', ref, value, x, y, n1, n2, rot, fp)


def flag(net, x, y):
    """PWR_FLAG tied to a net through a labelled stub."""
    pf = power('PWR_FLAG', (x, y), 0)
    wire((x, y), (x, g(y + 2.54)))
    if net in POWER:
        power(net, (x, g(y + 2.54)), 180 if net != 'GND' else 0)
    else:
        label(net, (x, g(y + 2.54)), 270)
    return pf

# ================================================================= 1) W5500 MODULE SOCKETS
block((12.7, 17.78), (154.94, 124.46), '1) W5500 ETHERNET MODULU (USR-ES1 / W5500 Lite) - SPI2')
SOCK = 'Connector_PinSocket_2.54mm:PinSocket_1x06_P2.54mm_Vertical'
J1 = Part('Connector_Generic', 'Conn_01x06', 'J401', 'W5500 J1', 76.2, 50.8, 0, footprint=SOCK)
J1.ref_at = (78.74, 43.18, 'left')
J1.val_at = (78.74, 45.72, 'left')
for nb, net in (('1', 'GND'), ('3', 'ETH_MOSI'), ('4', 'ETH_SCK'), ('5', 'ETH_CS'), ('6', 'ETH_INT')):
    conn(J1, nb, net, 2.54 if net in POWER else 7.62)
p1, p2 = J1.p('1'), J1.p('2')
wire(p2, (g(p2[0] - 2.54), p2[1]), (g(p1[0] - 2.54), p1[1]))
junction((g(p1[0] - 2.54), p1[1]))
J2 = Part('Connector_Generic', 'Conn_01x06', 'J402', 'W5500 J2', 76.2, 88.9, 0, footprint=SOCK)
J2.ref_at = (78.74, 81.28, 'left')
J2.val_at = (78.74, 83.82, 'left')
for nb, net in (('1', 'GND'), ('4', 'NC'), ('5', 'ETH_RST'), ('6', 'ETH_MISO')):
    conn(J2, nb, net, 2.54 if net in POWER else 7.62)
p2, p3 = J2.p('2'), J2.p('3')
xb = g(p2[0] - 2.54)
wire(p2, (xb, p2[1]), (xb, p3[1]))
wire(p3, (xb, p3[1]), (g(p3[0] - 7.62), p3[1]))
junction((xb, p3[1]))
power('+3V3', (g(p3[0] - 7.62), p3[1]), 90)
text('J401: 1 GND | 2 GND | 3 MOSI | 4 SCLK | 5 SCSn | 6 INTn\n'
     'J402: 1 GND | 2 3V3 | 3 3V3 | 4 NC | 5 RSTn | 6 MISO\n'
     'Pin sirasi: components101 W5500 Lite / USR-ES1 tablosu.\n'
     'PCB oncesi alinan modulun serigrafisiyle karsilastirilmali;\n'
     'iki 1x6 soket arasi mesafe modulden olculmeli.\n'
     'Modul yalniz 3,3 V ile beslenir (5 V pini/LDO yok).', (88.9, 25.4))

cap('C401', '10u', 101.6, 99.06, '+3V3', 'GND')
cap('C402', '100n', 111.76, 99.06, '+3V3', 'GND')
text('C401/C402 sokete yakin.\nW5500 ~132 mA (100 Mbps link):\nLD1117 (800 mA) yeterli.', (96.52, 111.76))

res('R401', '10k', 17.78, 93.98, '+3V3', 'ETH_CS')
res('R402', '10k', 27.94, 93.98, '+3V3', 'ETH_INT')
res('R403', '10k', 38.1, 93.98, '+3V3', 'ETH_RST')
text('R401-R403: MCU reset/bootloader sirasinda ve modul\ntakili degilken CS/INT/RST belirli seviyede kalir.', (17.78, 116.84))

# ================================================================= 2) NOTES / MCU interface
block((160.02, 17.78), (284.48, 124.46), '2) MCU BAGLANTILARI VE NOTLAR')
text('Global etiketler STM32F103VCT6 sayfasina (PLC_MCU) gider:\n'
     '  ETH_SCK   PB13  SPI2_SCK\n  ETH_MISO  PB14  SPI2_MISO\n  ETH_MOSI  PB15  SPI2_MOSI\n'
     '  ETH_CS    PD8   yazilim NSS (PB12 = RS-485 DIR)\n'
     '  ETH_INT   PD9   EXTI9 (DI2/PE9 EXTI kullanmamali; polling de olur)\n'
     '  ETH_RST   PD7   aktif-dusuk, en az 500 us LOW\n\n'
     'Neden SPI2: SPI1 bacaklari PA5/PA6 DAC2 ve HSC2 ile cakisir.\n'
     'SPI mod 0, SPI2 en fazla 18 MHz (APB1 36 MHz / 2).\n\n'
     'Kaynak: WIZnet W5500 Datasheet v1.1.0, Tablo 2:\n'
     '  SCSn ve RSTn dahili pull-up, INTn cikis (aktif-dusuk),\n'
     '  RSTn en az 500 us dusuk tutulmali, I/O 5 V toleransli.\n\n'
     'Turkiye stok (01.12.2026): W5500 ciplak entegre yok;\n'
     'Robotistan USR-ES1 ve Gorsu W5500 modulleri tukendi.\n'
     'Bu yuzden kart uzerine yalniz soket konur, modul stoga\n'
     'gelince takilir (Ethernet opsiyonel).', (162.56, 25.4))
flag('+3V3', 177.8, 106.68)
flag('GND', 193.04, 106.68)
text('PWR_FLAG: yalniz ERC icin;\ngercek kaynak guc sayfasi.', (200.66, 104.14))

# ---------------------------------------------------------------- sanity: every local label used at least twice
lonely = [n for n, c in net_use.items() if c < 2 and n not in GLOBAL]
if lonely:
    raise SystemExit(f'single-use labels: {lonely}')

# ---------------------------------------------------------------- write
title = [S('title_block'), [S('title'), 'Ethernet (W5500 modulu, SPI2)'],
         [S('date'), '2026-12-01'], [S('rev'), 'v1'],
         [S('comment'), 1, 'Referans: WIZnet W5500 Datasheet v1.1.0, components101 W5500 Lite pin tablosu'],
         [S('comment'), 2, 'Etiket isimleri PLC_MCU sayfasiyla eslesir']]
lib = [S('lib_symbols')] + list(lib_syms.values())
doc = [S('kicad_sch'), [S('version'), 20260306], [S('generator'), 'eeschema'], [S('generator_version'), '10.0'],
       [S('uuid'), ROOT_UUID], [S('paper'), 'A4'], title, lib]
for it in items:
    doc.append(it.emit())
doc += other
doc.append([S('sheet_instances'), [S('path'), '/', [S('page'), '1']]])
doc.append([S('embedded_fonts'), S('no')])
with open(os.path.join(OUT, PROJECT + '.kicad_sch'), 'w', encoding='utf-8', newline='\n') as f:
    f.write(sexp.dump(doc) + '\n')
pro = os.path.join(OUT, PROJECT + '.kicad_pro')
if not os.path.exists(pro):
    with open(pro, 'w', encoding='utf-8') as f:
        json.dump({'meta': {'filename': PROJECT + '.kicad_pro', 'version': 3}}, f, indent=2)
print('ok', len(items), 'symbols', len(other), 'items')

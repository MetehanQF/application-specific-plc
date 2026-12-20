import json
import os
import sys
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sexp  # noqa: E402
from sexp import Sym as S  # noqa: E402

LIB = 'C:/Program Files/KiCad/10.0/share/kicad/symbols/'
OUT = sys.argv[1]
PROJECT = 'PLC_Programlama_FT232RL'
ROOT_UUID = str(uuid.uuid5(uuid.NAMESPACE_URL, 'plc-progft-root'))
_n = [0]


def uid():
    _n[0] += 1
    return str(uuid.uuid5(uuid.NAMESPACE_URL, f'plc-progft-{_n[0]}'))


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
SUPPLY = ('+3V3', '+5V', 'VBUS', 'PWR_FLAG')


def power(name, p, rot=0):
    _pwr[0] += 1
    pp = Part('power', name, f'#PWR3{_pwr[0]:02d}', name, p[0], p[1], rot)
    up = name in SUPPLY
    body = {0: -1, 180: 1}.get(rot, 0) * (1 if up else -1)
    pp.val_at = (p[0], g(p[1] + body * 3.81), None)
    if rot in (90, 270):
        side = (-1 if rot == 90 else 1) * (1 if up else -1)
        pp.val_at = (g(p[0] + side * 3.81), p[1], 'left' if side > 0 else 'right')
    return pp


GLOBAL = {'PA9_U1TX': 'input', 'PA10_U1RX': 'output', 'NRST': 'bidirectional', 'BOOT0': 'input',
          'BOOT1': 'input', 'SWDIO': 'bidirectional', 'SWCLK': 'input'}
POWER = ('GND', '+3V3', '+5V', 'VBUS')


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


# ================================================================= 1) MINI USB -> FT232RL
block((12.7, 17.78), (200.66, 137.16), '1) MINI USB PROGRAMLAMA - FT232RL USB-UART (kaynak: FTDI DS_FT232R v2.10, Sekil 6.2 Self Powered)')
J1 = Part('Connector', 'USB_B_Mini', 'J301', 'USB_B_Mini', 27.94, 50.8, 0,
          footprint='Connector_USB:USB_Mini-B_Lumberg_2486_01_Horizontal')
J1.ref_at = (20.32, 40.64, 'left')
J1.val_at = (20.32, 43.18, 'left')
conn(J1, '1', 'VBUS')
conn(J1, '2', 'USB_DM')
conn(J1, '3', 'USB_DP')
conn(J1, '4', 'NC')
conn(J1, '5', 'GND')
conn(J1, 'SH', 'USB_SH')
res('R301', '1M', 22.86, 78.74, 'USB_SH', 'GND')
cap('C301', '4.7n', 33.02, 78.74, 'USB_SH', 'GND', fp='Capacitor_SMD:C_1206_3216Metric')
text('Kalkan: 1M // 4.7n ile GND', (17.78, 93.98))

# ESD / surge on the USB lines (v1.1 programming-port design)
D1 = Part('Diode', 'SMAJ5.0A', 'D301', 'SMAJ5.0A', 50.8, 78.74, 270, footprint='Diode_SMD:D_SMA')
D1.ref_at = (54.61, 78.74, None)
D1.val_at = (57.15, 78.74, None)
conn(D1, '1', 'VBUS')
conn(D1, '2', 'GND')
for i, (ref, net, x) in enumerate((('D302', 'USB_DP', 71.12), ('D303', 'USB_DM', 96.52))):
    d = Part('Diode', 'BAV99', ref, 'BAV99W', x, 76.2, 0, footprint='Package_TO_SOT_SMD:SOT-323_SC-70')
    d.ref_at = (x, 69.85, None)
    d.val_at = (x, 72.39, None)
    conn(d, '1', 'GND')
    conn(d, '2', 'VBUS')
    conn(d, '3', net)
text('ESD: SMAJ5.0A (VBUS) + BAV99W x2 (D+/D-)\nKonnektore en yakin yere', (43.18, 91.44))

U1 = Part('Interface_USB', 'FT232RL', 'U301', 'FT232RL', 139.7, 71.12, 0,
          footprint='Package_SO:SSOP-28_5.3x10.2mm_P0.65mm')
U1.ref_at = (144.78, 40.64, 'left')
U1.val_at = (144.78, 38.1, 'left')
for nb, net in (('15', 'USB_DP'), ('16', 'USB_DM'), ('17', 'FT_3V3OUT'), ('19', 'FT_RST'), ('26', 'GND'),
                ('27', 'NC'), ('28', 'NC'), ('20', '+5V'), ('4', '+3V3'),
                ('1', 'FT_TXD'), ('5', 'FT_RXD'), ('2', 'FT_DTR'), ('3', 'FT_RTS'),
                ('6', 'NC'), ('9', 'NC'), ('10', 'NC'), ('11', 'NC'),
                ('23', 'NC'), ('22', 'NC'), ('13', 'NC'), ('14', 'NC'), ('12', 'NC')):
    conn(U1, nb, net)
# AGND / GND pins tied on one bottom bar with a single GND symbol
bot = [U1.p(n) for n in ('25', '7', '18', '21')]
yb = g(bot[0][1] + 2.54)
for p in bot:
    wire(p, (p[0], yb))
wire((bot[0][0], yb), (bot[-1][0], yb))
for p in bot[1:-1]:
    junction((p[0], yb))
power('GND', (bot[1][0], yb), 0)

res('R302', '4k7', 86.36, 111.76, 'VBUS', 'FT_RST')
res('R303', '10k', 96.52, 111.76, 'FT_RST', 'GND')
text('RESET# = VBUS 4k7/10k bolucu (DS Sekil 6.2):\nUSB yokken FT232RL resette; D+ 1k5 pull-up\nUSB hattina akim basmaz.', (17.78, 127.0))
cap('C305', '100n', 111.76, 111.76, 'FT_3V3OUT', 'GND')
cap('C302', '100n', 162.56, 111.76, '+5V', 'GND')
cap('C303', '100n', 172.72, 111.76, '+5V', 'GND')
cap('C304', '4.7u', 182.88, 111.76, '+5V', 'GND')
cap('C306', '100n', 193.04, 111.76, '+3V3', 'GND')
text('C302-C304: VCC (DS Sekil 6.2), C305: 3V3OUT, C306: VCCIO\nVCC = kart +5V (dahili osilatorle VCC 4,0-5,25 V olmali)\n'
     'VCCIO = +3V3 -> TXD/RXD/DTR#/RTS# 3,3 V seviyesinde\n'
     'Kristal yok (dahili osilator). D+/D- seri direnc ve 1k5\npull-up entegrede. CBUS0-4 bos.', (127.0, 123.19))
text('USB VBUS yalnizca RESET# algilama ve ESD icin;\nFT232RL kartin +5V/+3V3 rayindan beslenir.', (17.78, 119.38))

# ================================================================= 2) RS-232 -> MAX3232
block((12.7, 142.24), (200.66, 228.6), '2) RS-232 PROGRAMLAMA - MAX3232 (kaynak: FX3U RS-232 blogu, kanal 2)')
J2 = Part('Connector', 'DE9_Socket', 'J302', 'DB9 Disi', 27.94, 185.42, 180,
          footprint='Connector_Dsub:DSUB-9_Socket_Horizontal_P2.77x2.84mm_EdgePinOffset9.90mm_Housed_MountingHolesOffset11.32mm')
J2.ref_at = (22.86, 170.18, 'left')
J2.val_at = (22.86, 172.72, 'left')
for nb, net in (('1', 'NC'), ('2', 'DB9_TX'), ('3', 'DB9_RX'), ('4', 'NC'), ('5', 'GND'), ('6', 'NC'),
                ('7', 'NC'), ('8', 'NC'), ('9', 'NC')):
    conn(J2, nb, net)
text('Pin 2 = TX (PLC->PC), Pin 3 = RX (PC->PLC), Pin 5 = GND\nStandart USB-RS232 kablo (PC=DTE) dogrudan takilir.',
     (17.78, 205.74))

res('R306', '100R', 55.88, 160.02, 'DB9_TX', 'MAX_T2OUT', 90)
res('R307', '100R', 55.88, 170.18, 'DB9_RX', 'MAX_R2IN', 90)
for ref, net, x in (('D304', 'MAX_T2OUT', 71.12), ('D305', 'MAX_R2IN', 81.28)):
    d = Part('Diode', 'SMAJ15CA', ref, 'P4SMAJ15CA', x, 187.96, 270, footprint='Diode_SMD:D_SMA')
    d.ref_at = (g(x + 2.54), 186.69, 'left')
    d.val_at = (g(x + 2.54), 189.23, 'left')
    conn(d, '1', net)
    conn(d, '2', 'GND')

U2 = Part('Interface_UART', 'MAX3232', 'U302', 'MAX3232', 129.54, 185.42, 0,
          footprint='Package_SO:SOIC-16_3.9x9.9mm_P1.27mm')
U2.ref_at = (132.08, 152.4, 'left')
U2.val_at = (132.08, 218.44, 'left')
for nb, net in (('1', 'MAX_C1P'), ('3', 'MAX_C1N'), ('4', 'MAX_C2P'), ('5', 'MAX_C2N'), ('2', 'MAX_VP'),
                ('6', 'MAX_VN'), ('11', 'GND'), ('10', 'MAX_T2IN'), ('12', 'NC'), ('9', 'MAX_R2OUT'),
                ('14', 'NC'), ('13', 'NC'), ('7', 'MAX_T2OUT'), ('8', 'MAX_R2IN'), ('16', '+3V3'), ('15', 'GND')):
    conn(U2, nb, net)
cap('C307', '100n', 96.52, 160.02, 'MAX_C1P', 'MAX_C1N')
cap('C308', '100n', 167.64, 160.02, 'MAX_C2P', 'MAX_C2N')
cap('C309', '100n', 177.8, 160.02, 'MAX_VP', '+3V3')
cap('C310', '100n', 187.96, 160.02, 'MAX_VN', 'GND')
cap('C311', '100n', 167.64, 210.82, '+3V3', 'GND')
cap('C312', '10u', 177.8, 210.82, '+3V3', 'GND')
res('R308', '10k', 96.52, 210.82, '+3V3', 'MAX_T2IN')
text('Kanal 1 kullanilmaz: T1IN GND, T1OUT/R1IN/R1OUT bos.\nR308: secici RS-232 disindayken T2IN bosta kalmasin.',
     (86.36, 220.98))

# ================================================================= 3) LINE SELECTOR 74HC4053
block((205.74, 17.78), (309.88, 137.16), '3) HAT SECICI (USB / RS-232) - 74HC4053')
U3 = Part('4xxx', '4053', 'U303', '74HC4053', 254.0, 71.12, 0, footprint='Package_SO:SOIC-16_3.9x9.9mm_P1.27mm')
U3.ref_at = (256.54, 46.99, 'left')
U3.val_at = (256.54, 95.25, 'left')
for nb, net in (('12', 'FT_RXD'), ('13', 'MAX_T2IN'), ('2', 'FT_TXD'), ('1', 'MAX_R2OUT'), ('5', 'GND'),
                ('3', 'GND'), ('6', 'GND'), ('11', 'SEL'), ('10', 'SEL'), ('9', 'GND'), ('14', 'PA9_U1TX'),
                ('15', 'PA10_U1RX'), ('4', 'NC'), ('16', '+3V3'), ('7', 'GND'), ('8', 'GND')):
    conn(U3, nb, net, 5.08 if nb in ('14', '15') else 2.54)
cap('C313', '100n', 289.56, 50.8, '+3V3', 'GND')
res('R309', '10k', 289.56, 88.9, '+3V3', 'PA10_U1RX')
res('R310', '10k', 279.4, 88.9, '+3V3', 'FT_RXD')

SW1 = Part('Switch', 'SW_SPDT', 'SW301', 'USB / RS-232', 228.6, 116.84, 0,
           footprint='Button_Switch_THT:SW_Slide_SPDT_Straight_CK_OS102011MS2Q')
SW1.ref_at = (223.52, 109.22, 'left')
SW1.val_at = (223.52, 124.46, 'left')
conn(SW1, '2', 'SEL')
conn(SW1, '1', '+3V3')
conn(SW1, '3', 'GND')
res('R311', '10k', 246.38, 116.84, 'SEL', 'GND')
text('SEL = 0 (GND): USB    -> X0/Y0 = FT232RL\nSEL = 1 (3V3): RS-232 -> X1/Y1 = MAX3232\n'
     'X: PA9 (MCU TX) -> FT RXD / MAX T2IN\nY: PA10 (MCU RX) <- FT TXD / MAX R2OUT\nZ kanali kullanilmaz.',
     (256.54, 104.14))

# ================================================================= 4) AUTO BOOT / RESET
block((205.74, 142.24), (406.4, 228.6), '4) BOOT / RESET KONTROLU - DTR#/RTS# otomatik yukleme (kaynak: CZ "tek tus yukleme")')
res('R312', '10k', 215.9, 162.56, '+3V3', 'FT_DTR')
res('R313', '1k', 228.6, 172.72, 'FT_DTR', 'Q1_B', 90)
Q1 = Part('Transistor_BJT', 'Q_NPN_BEC', 'Q301', 'S8050', 243.84, 172.72, 0,
          footprint='Package_TO_SOT_SMD:SOT-23')
Q1.ref_at = (248.92, 171.45, 'left')
Q1.val_at = (248.92, 173.99, 'left')
conn(Q1, '1', 'Q1_B')
conn(Q1, '2', 'FT_RTS')
conn(Q1, '3', 'RST_Q')
res('R314', '10k', 266.7, 162.56, '+3V3', 'RST_Q')
D6 = Part('Diode', '1N4148W', 'D306', '1N4148W', 279.4, 172.72, 0, footprint='Diode_SMD:D_SOD-123')
D6.ref_at = (279.4, 167.64, None)
D6.val_at = (279.4, 177.8, None)
conn(D6, '1', 'RST_Q')
conn(D6, '2', 'NRST')

res('R315', '10k', 215.9, 200.66, '+3V3', 'FT_RTS')
res('R316', '1k', 228.6, 210.82, 'FT_RTS', 'Q2_B', 90)
Q2 = Part('Transistor_BJT', 'Q_PNP_BEC', 'Q302', 'S8550', 243.84, 210.82, 0,
          footprint='Package_TO_SOT_SMD:SOT-23')
Q2.ref_at = (248.92, 209.55, 'left')
Q2.val_at = (248.92, 212.09, 'left')
conn(Q2, '1', 'Q2_B')
conn(Q2, '2', '+3V3')
conn(Q2, '3', 'Q2_C')
res('R317', '1k', 271.78, 205.74, 'Q2_C', 'BOOT0', 90)

res('R318', '10k', 307.34, 205.74, 'BOOT0', 'GND')
SW2 = Part('Switch', 'SW_Push', 'SW302', 'BOOT', 322.58, 165.1, 0, footprint='Button_Switch_SMD:SW_SPST_PTS645Sx43SMTR92')
SW2.ref_at = (322.58, 160.02, None)
SW2.val_at = (322.58, 168.91, None)
conn(SW2, '1', 'BOOT0')
conn(SW2, '2', 'BOOT_SW')
res('R319', '1k', 340.36, 165.1, 'BOOT_SW', '+3V3', 90)
SW3 = Part('Switch', 'SW_Push', 'SW303', 'RESET', 322.58, 190.5, 0, footprint='Button_Switch_SMD:SW_SPST_PTS645Sx43SMTR92')
SW3.ref_at = (322.58, 185.42, None)
SW3.val_at = (322.58, 194.31, None)
conn(SW3, '1', 'NRST')
conn(SW3, '2', 'GND')
cap('C314', '100n', 345.44, 205.74, 'NRST', 'GND')
text('OTOMATIK YUKLEME (blok 4):\n'
     'DTR#=1, RTS#=0 -> Q301 iletimde (baz DTR#, emetor RTS#), D306 ile NRST=0\n'
     'RTS#=0 -> Q302 iletimde, BOOT0=1 (sistem bootloader)\n'
     'Bosta (DTR#=RTS#=1): ikisi de kesimde\n'
     'D306: RESET butonu ve RS-232 yolu transistorden yalitilir\n'
     'RS-232: BOOT basili -> RESET bas-birak -> BOOT birak',
     (317.5, 68.58))

# ================================================================= 5) SWD + BOOT1
block((12.7, 233.68), (200.66, 284.48), '5) ST-LINK / SWD (ikincil programlama) ve BOOT1')
J3 = Part('Connector_Generic', 'Conn_01x05', 'J303', 'SWD', 60.96, 259.08, 0,
          footprint='Connector_PinHeader_2.54mm:PinHeader_1x05_P2.54mm_Vertical')
J3.ref_at = (63.5, 251.46, 'left')
J3.val_at = (63.5, 254.0, 'left')
for nb, net in (('1', 'SWDIO'), ('2', 'SWCLK'), ('3', 'NRST'), ('4', '+3V3'), ('5', 'GND')):
    conn(J3, nb, net, 7.62 if net not in POWER else 2.54)
text('1 SWDIO | 2 SWCLK | 3 NRST | 4 +3V3 | 5 GND', (78.74, 246.38))
res('R320', '10k', 127.0, 259.08, 'BOOT1', 'GND')
text('BOOT1 (PB2) = 0 -> BOOT0=1 iken\nsistem bootloader (USART1)', (134.62, 254.0))

# ================================================================= 6) MCU interface + power flags
block((314.96, 17.78), (406.4, 137.16), '6) MCU BAGLANTILARI (PLC_MCU sayfasi)')
text('Global etiketler STM32F103VCT6 sayfasina gider:\n'
     '  PA9_U1TX   USART1_TX (pin 68)\n  PA10_U1RX  USART1_RX (pin 69)\n'
     '  BOOT0      pin 94\n  BOOT1      PB2 (pin 37)\n  NRST       pin 14\n'
     '  SWDIO      PA13 (pin 72)\n  SWCLK      PA14 (pin 76)\n\n'
     'PLC_MCU sayfasinda da ayni global etiketler var.\n'
     'SWD (J303) ve BOOT1 (R320) yalnizca bu sayfada.',
     (317.5, 25.4))
text('+5V ve +3V3: guc sayfasindan gelir.\nPWR_FLAG yalniz ERC icin.', (345.44, 119.38))
flag('+5V', 322.58, 116.84)
flag('+3V3', 335.28, 116.84)

# ---------------------------------------------------------------- notes
text('NOT: Kavramsal semada A0 = USB-UART TXD -> USART1_TX yaziyordu (iki cikis karsi karsiya).\n'
     'Burada duzeltildi: MCU TX -> FT232RL RXD / MAX3232 T2IN, MCU RX <- FT232RL TXD / MAX3232 R2OUT.\nALTERNATIF: CH340G yerine FTDI FT232RL (Gorsu, stokta). Bloklar 2-5 ana semayla ayni.',
     (205.74, 233.68))

# ---------------------------------------------------------------- sanity: every local label used at least twice
lonely = [n for n, c in net_use.items() if c < 2 and n not in GLOBAL]
if lonely:
    raise SystemExit(f'single-use labels: {lonely}')

# ---------------------------------------------------------------- write
title = [S('title_block'), [S('title'), 'Programlama Devresi - FT232RL alternatifi (USB / RS-232 -> USART1, BOOT/RESET, SWD)'],
         [S('date'), '2026-12-01'], [S('rev'), 'v2-FT'],
         [S('comment'), 1, 'Referans: FTDI DS_FT232R v2.10 Sekil 6.2, CZ miniSTM32F103VE oto-boot, FX3U RS-232, ST AN2586'],
         [S('comment'), 2, 'Etiket isimleri PLC_MCU sayfasiyla eslesir']]
lib = [S('lib_symbols')] + list(lib_syms.values())
doc = [S('kicad_sch'), [S('version'), 20260306], [S('generator'), 'eeschema'], [S('generator_version'), '10.0'],
       [S('uuid'), ROOT_UUID], [S('paper'), 'A3'], title, lib]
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

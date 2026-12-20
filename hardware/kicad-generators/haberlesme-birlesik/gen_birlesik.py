import json
import os
import sys
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sexp  # noqa: E402
from sexp import Sym as S  # noqa: E402

LIB = 'C:/Program Files/KiCad/10.0/share/kicad/symbols/'
OUT = sys.argv[1]
PROJECT = 'PLC_Haberlesme_Birlesik'
ROOT_UUID = str(uuid.uuid5(uuid.NAMESPACE_URL, 'plc-hab-root'))
_n = [0]


def uid():
    _n[0] += 1
    return str(uuid.uuid5(uuid.NAMESPACE_URL, f'plc-hab-{_n[0]}'))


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
    def __init__(self, lib, name, ref, value, x, y, rot=0, footprint=None, fields=None, mirror=None):
        self.sym = libsym(lib, name)
        self.lib_id = f'{lib}:{name}'
        self.ref, self.value, self.x, self.y, self.rot = ref, value, x, y, rot
        self.mirror = mirror
        self.footprint = footprint
        self.fields = fields or {}
        self.pins = {}
        self.dirs = {}
        for nb, nm, px, py, ang, typ in sexp.pins(self.sym):
            ox, oy = OUTWARD[ang]
            if mirror == 'y':  # flip left-right (KiCad 'mirror y'), used with rot 0 only
                px, ox = -px, -ox
            elif mirror == 'x':  # flip top-bottom
                py, oy = -py, -oy
            dx, dy = xform(px, py, rot)
            vx, vy = xform(ox, oy, rot)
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
        node = [S('symbol'), [S('lib_id'), self.lib_id], [S('at'), self.x, self.y, self.rot]] + ([[S('mirror'), S(self.mirror)]] if self.mirror else []) + [[S('unit'), 1],
                [S('body_style'), 1], [S('exclude_from_sim'), S('no')], [S('in_bom'), S('yes')],
                [S('on_board'), S('yes')], [S('in_pos_files'), S('yes')], [S('dnp'), S('no')], [S('uuid'), uid()]]
        for k, v in props.items():
            if k == 'Reference':
                at, just, hide = ref_at, ref_at[2], self.ref.startswith('#')
            elif k == 'Value':
                at, just, hide = val_at, val_at[2], self.hide_val
            else:
                at, just, hide = (self.x, self.y, None), None, True
            if self.rot == 180 and just in ('left', 'right'):
                just = 'right' if just == 'left' else 'left'
            eff = [S('effects'), font()]
            if just:
                eff.append([S('justify'), S(just)])
            pr = [S('property'), k, v, [S('at'), at[0], at[1], (360 - self.rot) % 360 if self.rot in (90, 270) else 0]]  # keep text horizontal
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
    pp = Part('power', name, f'#PWR5{_pwr[0]:02d}', name, p[0], p[1], rot)
    up = name in SUPPLY
    body = {0: -1, 180: 1}.get(rot, 0) * (1 if up else -1)
    pp.val_at = (p[0], g(p[1] + body * 3.81), None)
    if rot in (90, 270):
        side = (-1 if rot == 90 else 1) * (1 if up else -1)
        pp.val_at = (g(p[0] + side * 3.81), p[1], 'left' if side > 0 else 'right')
    return pp


GLOBAL = {'PA9_U1TX': 'input', 'PA10_U1RX': 'output', 'NRST': 'bidirectional', 'BOOT0': 'input',
          'BOOT1': 'input', 'SWDIO': 'bidirectional', 'SWCLK': 'input',
          'ETH_SCK': 'input', 'ETH_MISO': 'output', 'ETH_MOSI': 'input', 'ETH_CS': 'input', 'ETH_INT': 'output',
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


# =====================================================================================================
# Birlesik haberlesme semasi (gorsel): PLC_Programlama + PLC_Ethernet tek sayfada.
# Parcalar arasi baglantilar kablo ile cizilir; yalnizca MCU'ya giden hatlarda global etiket vardir.
# Elektriksel olarak iki kaynak semayla aynidir (netlist karsilastirmasi ile kontrol edilir).
# =====================================================================================================
SEG = []
JN = []


def W(*pts):
    for a, b in zip(pts, pts[1:]):
        SEG.append(((g(a[0]), g(a[1])), (g(b[0]), g(b[1]))))


def Jn(p):
    JN.append((g(p[0]), g(p[1])))


def P(lib, name, ref, val, x, y, rot=0, fp=None, mirror=None, ref_at=None, val_at=None):
    pt = Part(lib, name, ref, val, x, y, rot, footprint=fp, mirror=mirror)
    pt.ref_at = ref_at or (g(x + 2.54), g(y - 1.27), 'left')
    pt.val_at = val_at or (g(x + 2.54), g(y + 1.27), 'left')
    return pt


def RES(ref, val, x, y, rot=0, **kw):
    if rot in (90, 270) and 'ref_at' not in kw:
        kw['ref_at'], kw['val_at'] = (x, g(y - 2.54), None), (x, g(y + 2.54), None)
    return P('Device', 'R', ref, val, x, y, rot, R_FP, **kw)


def CAP(ref, val, x, y, rot=0, fp=C_FP, **kw):
    if rot in (90, 270) and 'ref_at' not in kw:
        kw['ref_at'], kw['val_at'] = (x, g(y - 2.54), None), (x, g(y + 2.54), None)
    return P('Device', 'C', ref, val, x, y, rot, fp, **kw)


def left(x, y):
    return (g(x - 2.54), g(y - 1.27), 'right'), (g(x - 2.54), g(y + 1.27), 'right')


def title(s, p):
    text(s, p, 1.5, True)


# ----------------------------------------------------------------------------------- 1) MINI USB - CH340G
title('1) MINI USB - CH340G (WCH CH340 datasheet, 3,3 V)', (17.78, 17.78))
J301 = P('Connector', 'USB_B_Mini', 'J301', 'USB_B_Mini', 35.56, 50.8, 0,
         'Connector_USB:USB_Mini-B_Lumberg_2486_01_Horizontal', ref_at=(27.94, 39.37, 'left'),
         val_at=(27.94, 41.91, 'left'))
nc(J301.p('4'))
conn(J301, '5', 'GND')
R301 = RES('R301', '1M', 22.86, 73.66, ref_at=left(22.86, 73.66)[0], val_at=left(22.86, 73.66)[1])
C301 = CAP('C301', '4.7n', 30.48, 73.66, fp='Capacitor_SMD:C_1206_3216Metric')
W(J301.p('SH'), (33.02, 66.04), (22.86, 66.04), R301.p('1'))
W((30.48, 66.04), C301.p('1'))
Jn((30.48, 66.04))
conn(R301, '2', 'GND')
conn(C301, '2', 'GND')

# VBUS rail with ESD parts
D301 = P('Diode', 'SMAJ5.0A', 'D301', 'SMAJ5.0A', 48.26, 38.1, 270, 'Diode_SMD:D_SMA',
         ref_at=(50.8, 36.83, 'left'), val_at=(50.8, 39.37, 'left'))
D302 = P('Diode', 'BAV99', 'D302', 'BAV99W', 71.12, 40.64, 0, 'Package_TO_SOT_SMD:SOT-323_SC-70',
         ref_at=(71.12, 36.83, None), val_at=(74.93, 45.72, 'left'))
D303 = P('Diode', 'BAV99', 'D303', 'BAV99W', 93.98, 63.5, 180, 'Package_TO_SOT_SMD:SOT-323_SC-70',
         ref_at=(93.98, 67.31, None), val_at=(93.98, 69.85, None))
W(J301.p('1'), (43.18, 33.02), (86.36, 33.02), D303.p('2'))
W(D301.p('1'), (48.26, 33.02))
Jn((48.26, 33.02))
conn(D301, '2', 'GND')
W(D302.p('2'), (78.74, 33.02))
Jn((78.74, 33.02))
power('GND', D302.p('1'), 0)
power('GND', D303.p('1'), 0)
# D+ / D- straight to the CH340G
W(J301.p('3'), (121.92, 50.8))
W(J301.p('2'), (121.92, 53.34))
W(D302.p('3'), (71.12, 50.8))
Jn((71.12, 50.8))
W(D303.p('3'), (93.98, 53.34))
Jn((93.98, 53.34))

U301 = P('Interface_USB', 'CH340G', 'U301', 'CH340G', 132.08, 53.34, 0, 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm',
         ref_at=(137.16, 33.02, 'left'), val_at=(137.16, 35.56, 'left'))
conn(U301, '15', 'GND')
conn(U301, '1', 'GND')
conn(U301, '16', '+3V3')
W(U301.p('4'), (132.08, 35.56), (129.54, 35.56))
Jn((129.54, 35.56))
for nb in ('9', '10', '11', '12'):
    nc(U301.p(nb))
Y301 = P('Device', 'Crystal', 'Y301', '12MHz', 109.22, 78.74, 0, 'Crystal:Crystal_HC49-4H_Vertical',
         ref_at=(109.22, 72.39, None), val_at=(109.22, 74.93, None))
W(U301.p('7'), (105.41, 58.42), Y301.p('1'))
W(U301.p('8'), (113.03, 63.5), Y301.p('2'))
C302 = CAP('C302', '22p', 105.41, 85.09, ref_at=left(105.41, 85.09)[0], val_at=left(105.41, 85.09)[1])
C303 = CAP('C303', '22p', 113.03, 85.09)
W(Y301.p('1'), C302.p('1'))
W(Y301.p('2'), C303.p('1'))
Jn(Y301.p('1'))
Jn(Y301.p('2'))
conn(C302, '2', 'GND')
conn(C303, '2', 'GND')
C304 = CAP('C304', '100n', 114.3, 27.94, ref_at=left(114.3, 27.94)[0], val_at=left(114.3, 27.94)[1])
C305 = CAP('C305', '100n', 121.92, 27.94)
for c in (C304, C305):
    conn(c, '1', '+3V3')
    conn(c, '2', 'GND')
text('Kalkan: 1M // 4,7n', (17.78, 86.36))
text('ESD: SMAJ5.0A (VBUS)\n+ BAV99W x2 (D+/D-)', (40.64, 86.36))

# ----------------------------------------------------------------------------------- 2) RS-232 - MAX3232
title('2) RS-232 - MAX3232 (FX3U RS-232 blogu, kanal 2)', (17.78, 119.38))
U302 = P('Interface_UART', 'MAX3232', 'U302', 'MAX3232', 101.6, 160.02, 0, 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm',
         mirror='y', ref_at=(109.22, 187.96, 'left'), val_at=(109.22, 190.5, 'left'))
for nb in ('14', '13', '12'):
    nc(U302.p(nb))
conn(U302, '11', 'GND')
conn(U302, '16', '+3V3')
conn(U302, '15', 'GND')
C307 = CAP('C307', '100n', 127.0, 140.97)
W(U302.p('1'), C307.p('1'))
W(U302.p('3'), C307.p('2'))
C308 = CAP('C308', '100n', 76.2, 140.97, ref_at=left(76.2, 140.97)[0], val_at=left(76.2, 140.97)[1])
W(U302.p('4'), C308.p('1'))
W(U302.p('5'), C308.p('2'))
C309 = CAP('C309', '100n', 66.04, 146.05, 180, ref_at=left(66.04, 146.05)[0], val_at=left(66.04, 146.05)[1])
W(U302.p('2'), C309.p('1'))
conn(C309, '2', '+3V3')
C310 = CAP('C310', '100n', 71.12, 157.48, 270)
W(U302.p('6'), C310.p('1'))
conn(C310, '2', 'GND')
C311 = CAP('C311', '100n', 129.54, 124.46, ref_at=left(129.54, 124.46)[0], val_at=left(129.54, 124.46)[1])
C312 = CAP('C312', '10u', 137.16, 124.46)
for c in (C311, C312):
    conn(c, '1', '+3V3')
    conn(c, '2', 'GND')
R308 = RES('R308', '10k', 134.62, 157.48)
conn(R308, '1', '+3V3')

J302 = P('Connector', 'DE9_Socket', 'J302', 'DB9 Disi', 35.56, 172.72, 0,
         'Connector_Dsub:DSUB-9_Socket_Horizontal_P2.77x2.84mm_EdgePinOffset9.90mm_Housed_MountingHolesOffset11.32mm',
         mirror='y', ref_at=(27.94, 154.94, 'left'), val_at=(27.94, 157.48, 'left'))
for nb in ('1', '6', '7', '8', '4', '9'):
    nc(J302.p(nb))
conn(J302, '5', 'GND')
R306 = RES('R306', '100R', 55.88, 167.64, 90, ref_at=(55.88, 162.56, None), val_at=(55.88, 165.1, None))
R307 = RES('R307', '100R', 58.42, 187.96, 90)
D304 = P('Diode', 'SMAJ15CA', 'D304', 'P4SMAJ15CA', 68.58, 171.45, 270, 'Diode_SMD:D_SMA',
         ref_at=(66.04, 170.18, 'right'), val_at=(66.04, 172.72, 'right'))
D305 = P('Diode', 'SMAJ15CA', 'D305', 'P4SMAJ15CA', 71.12, 191.77, 270, 'Diode_SMD:D_SMA',
         ref_at=(73.66, 190.5, 'left'), val_at=(73.66, 193.04, 'left'))
W(J302.p('2'), R306.p('1'))
W(R306.p('2'), D304.p('1'), U302.p('7'))
Jn(D304.p('1'))
conn(D304, '2', 'GND')
W(J302.p('3'), (50.8, 172.72), (50.8, 187.96), R307.p('1'))
W(R307.p('2'), D305.p('1'), (78.74, 187.96), (78.74, 177.8), U302.p('8'))
Jn(D305.p('1'))
conn(D305, '2', 'GND')
text('DB9: 2 = TX (PLC->PC), 3 = RX (PC->PLC), 5 = GND\nStandart USB-RS232 kablo dogrudan takilir.',
     (17.78, 205.74))

# ----------------------------------------------------------------------------------- 3) LINE SELECTOR
title('3) HAT SECICI (USB / RS-232) - 74HC4053', (165.1, 17.78))
U303 = P('4xxx', '4053', 'U303', '74HC4053', 182.88, 60.96, 0, 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm',
         ref_at=(187.96, 36.83, 'left'), val_at=(187.96, 90.17, 'left'))
# CH340G <-> selector
W(U301.p('3'), U303.p('12'))                                              # CH RXD <- X0
W(U301.p('2'), (147.32, 43.18), (147.32, 53.34), U303.p('2'))             # CH TXD -> Y0
R310 = RES('R310', '10k', 152.4, 38.1)
conn(R310, '1', '+3V3')
W(R310.p('2'), (152.4, 45.72))
Jn((152.4, 45.72))
# MAX3232 <-> selector
W(U302.p('10'), (154.94, 167.64), (154.94, 48.26), U303.p('13'))          # T2IN <- X1
W(R308.p('2'), (134.62, 167.64))
Jn((134.62, 167.64))
W(U302.p('9'), (157.48, 177.8), (157.48, 55.88), U303.p('1'))             # R2OUT -> Y1
# unused Z channel and enable to GND
W(U303.p('5'), (162.56, 60.96))
W(U303.p('3'), (167.64, 63.5))
W(U303.p('6'), (167.64, 68.58), (167.64, 60.96))
Jn((167.64, 60.96))
Jn((167.64, 63.5))
power('GND', (162.56, 60.96), 0)
nc(U303.p('4'))
conn(U303, '9', 'GND')
conn(U303, '16', '+3V3')
W(U303.p('8'), (182.88, 86.36), (185.42, 86.36), U303.p('7'))
power('GND', (182.88, 86.36), 0)
Jn((182.88, 86.36))
C313 = CAP('C313', '100n', 233.68, 33.02)
conn(C313, '1', '+3V3')
conn(C313, '2', 'GND')
# SEL
SW301 = P('Switch', 'SW_SPDT', 'SW301', 'USB / RS-232', 165.1, 101.6, 0,
          'Button_Switch_THT:SW_Slide_SPDT_Straight_CK_OS102011MS2Q',
          ref_at=(180.34, 99.06, 'left'), val_at=(180.34, 101.6, 'left'))
W(U303.p('11'), (160.02, 71.12), SW301.p('2'))
W(U303.p('10'), (160.02, 73.66))
Jn((160.02, 73.66))
W(SW301.p('1'), (175.26, 99.06))
power('+3V3', (175.26, 99.06), 0)
W(SW301.p('3'), (175.26, 104.14))
power('GND', (175.26, 104.14), 0)
R311 = RES('R311', '10k', 160.02, 109.22)
W(SW301.p('2'), R311.p('1'))
Jn(SW301.p('2'))
conn(R311, '2', 'GND')
# to MCU
W(U303.p('14'), (200.66, 45.72), (200.66, 60.96), (218.44, 60.96))
glabel('PA9_U1TX', (218.44, 60.96), 0, GLOBAL['PA9_U1TX'])
W(U303.p('15'), (218.44, 53.34))
glabel('PA10_U1RX', (218.44, 53.34), 0, GLOBAL['PA10_U1RX'])
R309 = RES('R309', '10k', 210.82, 45.72)
conn(R309, '1', '+3V3')
W(R309.p('2'), (210.82, 53.34))
Jn((210.82, 53.34))
text('SEL = 0: USB (CH340G)\nSEL = 1: RS-232 (MAX3232)', (180.34, 106.68))

# ----------------------------------------------------------------------------------- 4) AUTO BOOT / RESET + SWD
title('4) OTOMATIK BOOT / RESET (CZ "tek tus yukleme") + SWD', (162.56, 195.58))
# DTR# chain -> Q301 (NPN) -> D306 -> NRST
W(U301.p('13'), (149.86, 60.96), (149.86, 139.7), (171.45, 139.7))
R312 = RES('R312', '10k', 162.56, 132.08)
conn(R312, '1', '+3V3')
W(R312.p('2'), (162.56, 139.7))
Jn((162.56, 139.7))
R313 = RES('R313', '1k', 175.26, 139.7, 90)
Q301 = P('Transistor_BJT', 'Q_NPN_BEC', 'Q301', 'S8050', 187.96, 139.7, 0, 'Package_TO_SOT_SMD:SOT-23',
         ref_at=(193.04, 138.43, 'left'), val_at=(193.04, 140.97, 'left'))
W(R313.p('2'), Q301.p('1'))
R314 = RES('R314', '10k', 190.5, 123.19, ref_at=left(190.5, 123.19)[0], val_at=left(190.5, 123.19)[1])
conn(R314, '1', '+3V3')
D306 = P('Diode', '1N4148W', 'D306', '1N4148W', 199.39, 129.54, 0, 'Diode_SMD:D_SOD-123',
         ref_at=(199.39, 123.19, None), val_at=(199.39, 125.73, None))
W(Q301.p('3'), (190.5, 129.54), D306.p('1'))
W(R314.p('2'), (190.5, 129.54))
Jn((190.5, 129.54))
# RTS# chain -> Q301 emitter, Q302 (PNP) -> BOOT0
W(U301.p('14'), (147.32, 63.5), (147.32, 152.4), (204.47, 152.4))
R315 = RES('R315', '10k', 143.51, 147.32, 90)
W(R315.p('1'), (139.7, 144.78))
power('+3V3', (139.7, 144.78), 0)
Jn((147.32, 147.32))
W(Q301.p('2'), (190.5, 152.4))
Jn((190.5, 152.4))
R316 = RES('R316', '1k', 208.28, 152.4, 90, ref_at=(208.28, 155.27, None), val_at=(208.28, 157.81, None))
Q302 = P('Transistor_BJT', 'Q_PNP_BEC', 'Q302', 'S8550', 220.98, 152.4, 0, 'Package_TO_SOT_SMD:SOT-23',
         mirror='x', ref_at=(226.06, 151.13, 'left'), val_at=(226.06, 153.67, 'left'))
W(R316.p('2'), Q302.p('1'))
power('+3V3', Q302.p('2'), 0)
R317 = RES('R317', '1k', 223.52, 163.83)
W(Q302.p('3'), R317.p('1'))
W(R317.p('2'), (223.52, 172.72))
# BOOT0 node
W((215.9, 172.72), (223.52, 172.72), (231.14, 172.72), (238.76, 172.72))
Jn((223.52, 172.72))
glabel('BOOT0', (215.9, 172.72), 180, GLOBAL['BOOT0'])
R318 = RES('R318', '10k', 231.14, 176.53)
Jn(R318.p('1'))
conn(R318, '2', 'GND')
SW302 = P('Switch', 'SW_Push', 'SW302', 'BOOT', 243.84, 172.72, 0, 'Button_Switch_SMD:SW_SPST_PTS645Sx43SMTR92',
          ref_at=(243.84, 167.64, None), val_at=(243.84, 176.53, None))
R319 = RES('R319', '1k', 256.54, 172.72, 90)
W(SW302.p('2'), R319.p('1'))
conn(R319, '2', '+3V3')
# NRST node
W(D306.p('2'), (210.82, 129.54), (231.14, 129.54), (238.76, 129.54), (243.84, 129.54))
glabel('NRST', (243.84, 129.54), 0, GLOBAL['NRST'])
SW303 = P('Switch', 'SW_Push', 'SW303', 'RESET', 210.82, 137.16, 270, 'Button_Switch_SMD:SW_SPST_PTS645Sx43SMTR92',
          ref_at=(213.36, 135.89, 'left'), val_at=(213.36, 138.43, 'left'))
W(SW303.p('1'), (210.82, 129.54))
Jn((210.82, 129.54))
conn(SW303, '2', 'GND')
C314 = CAP('C314', '100n', 231.14, 133.35, ref_at=left(231.14, 133.35)[0], val_at=left(231.14, 133.35)[1])
Jn(C314.p('1'))
conn(C314, '2', 'GND')
J303 = P('Connector_Generic', 'Conn_01x05', 'J303', 'SWD', 261.62, 139.7, 0,
         'Connector_PinHeader_2.54mm:PinHeader_1x05_P2.54mm_Vertical',
         ref_at=(259.08, 130.81, 'left'), val_at=(259.08, 149.86, 'left'))
W((238.76, 129.54), (238.76, 139.7), J303.p('3'))
Jn((238.76, 129.54))
conn(J303, '1', 'SWDIO')
conn(J303, '2', 'SWCLK')
conn(J303, '4', '+3V3')
conn(J303, '5', 'GND', 7.62)
R320 = RES('R320', '10k', 281.94, 142.24)
conn(R320, '1', 'BOOT1')
conn(R320, '2', 'GND')
text('DTR#=1, RTS#=0 -> Q301 iletimde -> NRST=0\nRTS#=0 -> Q302 iletimde -> BOOT0=1\nBosta (DTR#=RTS#=1): ikisi kesimde',
     (162.56, 182.88))

# ----------------------------------------------------------------------------------- 5) ETHERNET
title('5) ETHERNET - W5500 modul soketi (USR-ES1 / W5500 Lite), SPI2', (289.56, 17.78))
SOCK = 'Connector_PinSocket_2.54mm:PinSocket_1x06_P2.54mm_Vertical'
J401 = P('Connector_Generic', 'Conn_01x06', 'J401', 'W5500 J1', 370.84, 50.8, 0, SOCK)
J402 = P('Connector_Generic', 'Conn_01x06', 'J402', 'W5500 J2', 370.84, 81.28, 0, SOCK)
conn(J401, '1', 'GND')
W(J401.p('2'), (363.22, 48.26), (363.22, 45.72))
Jn((363.22, 45.72))
W(J401.p('3'), (355.6, 50.8), (355.6, 25.4), (320.04, 25.4))
glabel('ETH_MOSI', (320.04, 25.4), 180, GLOBAL['ETH_MOSI'])
W(J401.p('4'), (353.06, 53.34), (353.06, 27.94), (320.04, 27.94))
glabel('ETH_SCK', (320.04, 27.94), 180, GLOBAL['ETH_SCK'])
W(J401.p('5'), (350.52, 55.88), (350.52, 45.72), (320.04, 45.72))
glabel('ETH_CS', (320.04, 45.72), 180, GLOBAL['ETH_CS'])
W(J401.p('6'), (289.56, 58.42))
glabel('ETH_INT', (289.56, 58.42), 180, GLOBAL['ETH_INT'])
R401 = RES('R401', '10k', 340.36, 39.37)
power('+3V3', R401.p('1'), 0)
W(R401.p('2'), (340.36, 45.72))
Jn((340.36, 45.72))
R402 = RES('R402', '10k', 297.18, 52.07)
power('+3V3', R402.p('1'), 0)
W(R402.p('2'), (297.18, 58.42))
Jn((297.18, 58.42))
conn(J402, '1', 'GND')
W(J402.p('2'), (363.22, 78.74), (363.22, 81.28))
W(J402.p('3'), (363.22, 81.28), (358.14, 81.28))
Jn((363.22, 81.28))
power('+3V3', (358.14, 81.28), 90)
nc(J402.p('4'))
W(J402.p('5'), (320.04, 86.36))
glabel('ETH_RST', (320.04, 86.36), 180, GLOBAL['ETH_RST'])
R403 = RES('R403', '10k', 340.36, 80.01)
power('+3V3', R403.p('1'), 0)
W(R403.p('2'), (340.36, 86.36))
Jn((340.36, 86.36))
W(J402.p('6'), (355.6, 88.9), (355.6, 93.98), (320.04, 93.98))
glabel('ETH_MISO', (320.04, 93.98), 180, GLOBAL['ETH_MISO'])
C401 = CAP('C401', '10u', 391.16, 85.09, ref_at=left(391.16, 85.09)[0], val_at=left(391.16, 85.09)[1])
C402 = CAP('C402', '100n', 398.78, 85.09)
for c in (C401, C402):
    conn(c, '1', '+3V3')
    conn(c, '2', 'GND')
text('Pin sirasi components101 W5500 Lite tablosundan;\nPCB oncesi alinan modulle karsilastirilmali.', (289.56, 101.6))

# ----------------------------------------------------------------------------------- notes + power flags
text('BIRLESIK HABERLESME SEMASI (gorsel)\n'
     'Kaynak semalar: Programlama/PLC_Programlama.kicad_sch ve Ethernet/PLC_Ethernet.kicad_sch.\n'
     'Bloklar arasi baglantilar kablo ile cizildi; etiket yalnizca MCU (STM32F103VCT6)\n'
     'bacaklarina giden hatlarda var:\n'
     '  PA9_U1TX, PA10_U1RX, NRST, BOOT0, BOOT1, SWDIO, SWCLK,\n'
     '  ETH_SCK/MISO/MOSI (PB13/14/15), ETH_CS (PD8), ETH_INT (PD9), ETH_RST (PD7).\n'
     'Elektriksel olarak kaynak semalarla aynidir (netlist ile karsilastirildi).',
     (289.56, 160.02), 1.27)

# ---------------------------------------------------------------- wires: split at junctions, then emit
def on_seg(p, a, b):
    if a[0] == b[0] == p[0]:
        return min(a[1], b[1]) < p[1] < max(a[1], b[1])
    if a[1] == b[1] == p[1]:
        return min(a[0], b[0]) < p[0] < max(a[0], b[0])
    return False


for a, b in SEG:
    if a == b:
        continue
    cuts = sorted([p for p in set(JN) if on_seg(p, a, b)], key=lambda p: abs(p[0] - a[0]) + abs(p[1] - a[1]))
    pts = [a] + cuts + [b]
    wire(*pts)
for p in sorted(set(JN)):
    junction(p)

# ---------------------------------------------------------------- write
title_blk = [S('title_block'), [S('title'), 'Haberlesme - Birlesik Gorsel Sema (Mini USB, RS-232, Ethernet)'],
             [S('date'), '2026-12-02'], [S('rev'), 'v1'],
             [S('comment'), 1, 'PLC_Programlama (v2) + PLC_Ethernet (v1) birlesimi; devreler degistirilmedi'],
             [S('comment'), 2, 'Bloklar arasi kablo; yalniz MCU hatlarinda global etiket']]
lib = [S('lib_symbols')] + list(lib_syms.values())
doc = [S('kicad_sch'), [S('version'), 20260306], [S('generator'), 'eeschema'], [S('generator_version'), '10.0'],
       [S('uuid'), ROOT_UUID], [S('paper'), 'A3'], title_blk, lib]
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

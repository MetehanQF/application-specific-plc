import json
import math
import os
import sys
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sexp  # noqa: E402
from sexp import Sym as S  # noqa: E402

LIB = 'C:/Program Files/KiCad/10.0/share/kicad/symbols/'
OUT = sys.argv[1]
PROJECT = 'PLC_MCU'
ROOT_UUID = str(uuid.uuid5(uuid.NAMESPACE_URL, 'plc-mcu-root'))
_n = [0]


def uid():
    _n[0] += 1
    return str(uuid.uuid5(uuid.NAMESPACE_URL, f'plc-mcu-{_n[0]}'))


def font(size=1.27, bold=False):
    f = [S('font'), [S('size'), size, size]]
    if bold:
        f.append([S('bold'), S('yes')])
    return f


lib_syms = {}
items = []


def libsym(lib, name):
    key = f'{lib}:{name}'
    if key not in lib_syms:
        lib_syms[key] = sexp.lib_symbol(LIB + lib + '.kicad_sym', lib, name)
    return lib_syms[key]


def g(v):
    return round(v, 4)


def xform(px, py, rot, mirror=False):
    # library coords (y up) -> screen offset (y down), then CCW rotation on screen
    a, b = px, -py
    if mirror:
        a = -a
    for _ in range((rot // 90) % 4):
        a, b = b, -a
    return a, b


class Part:
    def __init__(self, lib, name, ref, value, x, y, rot=0, footprint=None, unit=1, fields=None):
        self.sym = libsym(lib, name)
        self.lib_id = f'{lib}:{name}'
        self.ref, self.value, self.x, self.y, self.rot = ref, value, x, y, rot
        self.footprint = footprint
        self.unit = unit
        self.fields = fields or {}
        self.pins = {}
        for nb, nm, px, py, ang, typ in sexp.pins(self.sym):
            dx, dy = xform(px, py, rot)
            self.pins.setdefault(nb, (g(x + dx), g(y + dy)))
            if nm and nm not in self.pins:
                self.pins['@' + nm] = (g(x + dx), g(y + dy))
        self.ref_at = None
        self.val_at = None
        items.append(self)

    def p(self, key):
        return self.pins[key]

    def emit(self):
        props = {}
        for pr in sexp.find(self.sym, 'property'):
            props[pr[1]] = pr[2]
        props['Reference'] = self.ref
        props['Value'] = self.value
        if self.footprint is not None:
            props['Footprint'] = self.footprint
        props.update(self.fields)
        ref_at = self.ref_at or (self.x + 2.54, self.y - 1.27, 'left')
        val_at = self.val_at or (self.x + 2.54, self.y + 1.27, 'left')
        node = [S('symbol'), [S('lib_id'), self.lib_id], [S('at'), self.x, self.y, self.rot], [S('unit'), self.unit],
                [S('body_style'), 1], [S('exclude_from_sim'), S('no')], [S('in_bom'), S('yes')],
                [S('on_board'), S('yes')], [S('in_pos_files'), S('yes')], [S('dnp'), S('no')], [S('uuid'), uid()]]
        for k, v in props.items():
            if k == 'Reference':
                at, just, hide = ref_at, ref_at[2], self.ref.startswith('#')
            elif k == 'Value':
                at, just, hide = val_at, val_at[2], False
            else:
                at, just, hide = (self.x, self.y, None), None, True
            eff = [S('effects'), font()]
            if just and self.rot not in (90, 270):
                eff.append([S('justify'), S(just)])
            pr = [S('property'), k, v, [S('at'), at[0], at[1], self.rot if self.rot in (90, 270) else 0]]
            if hide:
                pr.append([S('hide'), S('yes')])
            pr += [[S('show_name'), S('no')], [S('do_not_autoplace'), S('no')], eff]
            node.append(pr)
        seen = set()
        for nb, *_ in sexp.pins(self.sym):
            if nb in seen:
                continue
            seen.add(nb)
            node.append([S('pin'), nb, [S('uuid'), uid()]])
        node.append([S('instances'), [S('project'), PROJECT,
                                      [S('path'), '/' + ROOT_UUID, [S('reference'), self.ref], [S('unit'), self.unit]]]])
        return node


other = []
_pwr = [0]


def wire(*pts):
    for a, b in zip(pts, pts[1:]):
        other.append([S('wire'), [S('pts'), [S('xy'), a[0], a[1]], [S('xy'), b[0], b[1]]],
                      [S('stroke'), [S('width'), 0], [S('type'), S('default')]], [S('uuid'), uid()]])


def junction(p):
    other.append([S('junction'), [S('at'), p[0], p[1]], [S('diameter'), 0], [S('color'), 0, 0, 0, 0], [S('uuid'), uid()]])


def nc(p):
    other.append([S('no_connect'), [S('at'), p[0], p[1]], [S('uuid'), uid()]])


def just_for(rot):
    return {0: 'left', 90: 'left', 180: 'right', 270: 'right'}[rot]


def label(name, p, rot=0):
    other.append([S('label'), name, [S('at'), p[0], p[1], rot], [S('fields_autoplaced'), S('yes')],
                  [S('effects'), font(), [S('justify'), S(just_for(rot)), S('bottom')]], [S('uuid'), uid()]])


def glabel(name, p, rot=0, shape='bidirectional'):
    other.append([S('global_label'), name, [S('shape'), S(shape)], [S('at'), p[0], p[1], rot],
                  [S('fields_autoplaced'), S('yes')], [S('effects'), font(), [S('justify'), S(just_for(rot))]],
                  [S('uuid'), uid()],
                  [S('property'), 'Intersheetrefs', '${INTERSHEET_REFS}', [S('at'), p[0], p[1], 0],
                   [S('hide'), S('yes')], [S('show_name'), S('no')], [S('do_not_autoplace'), S('no')],
                   [S('effects'), font(), [S('justify'), S(just_for(rot))]]]])


def text(s, p, size=1.27, bold=False):
    other.append([S('text'), s, [S('exclude_from_sim'), S('no')], [S('at'), p[0], p[1], 0],
                  [S('effects'), font(size, bold), [S('justify'), S('left'), S('top')]], [S('uuid'), uid()]])


def rect(p1, p2):
    other.append([S('rectangle'), [S('start'), p1[0], p1[1]], [S('end'), p2[0], p2[1]],
                  [S('stroke'), [S('width'), 0], [S('type'), S('dash')]], [S('fill'), [S('type'), S('none')]],
                  [S('uuid'), uid()]])


def power(name, p, rot=0):
    _pwr[0] += 1
    pp = Part('power', name, f'#PWR0{_pwr[0]:02d}', name, p[0], p[1], rot)
    pp.ref_at = (p[0], p[1] + 6.35, 'left')
    if name == 'GND':
        pp.val_at = (p[0], p[1] + 3.81, None)
    elif name == 'PWR_FLAG':
        pp.val_at = (p[0], p[1] - 3.81, None)
    else:
        pp.val_at = (p[0], p[1] - 3.81, None)
    if rot in (90, 270):
        pp.val_at = (g(p[0] - (8.89 if name != 'GND' else 6.35)), p[1], None)
    pp.power = True
    return pp


def gnd(p):
    return power('GND', p)


def v33(p):
    return power('+3V3', p)


# ---------------------------------------------------------------- MCU
MX, MY = 210.82, 152.4
U = Part('MCU_ST_STM32F1', 'STM32F103VCTx', 'U201', 'STM32F103VCT6', MX, MY,
         footprint='Package_QFP:LQFP-100_14x14mm_P0.5mm')
U.ref_at = (MX - 20.32, MY - 76.2, 'left')
U.val_at = (MX + 10.16, MY - 76.2, 'left')

LEFT = {
    'NRST': ('g', 'NRST', 'bidirectional'), 'BOOT0': ('g', 'BOOT0', 'input'),
    'OSC_IN': ('l', 'HSE_IN'), 'OSC_OUT': ('l', 'HSE_OUT'),
    'PE0': ('l', 'RUN_LED'), 'PE1': ('l', 'ERR_LED'), 'PE2': ('l', 'RUN_STOP'),
    'PE3': None, 'PE4': None, 'PE5': None, 'PE6': None,
    'PD6': None, 'PD7': ('g', 'ETH_RST', 'output'), 'PD8': ('g', 'ETH_CS', 'output'),
    'PD9': ('g', 'ETH_INT', 'input'),
    'PD10': ('g', 'DO4', 'output'), 'PD11': ('g', 'DO5', 'output'),
    'PD12': ('g', 'DO0', 'output'), 'PD13': ('g', 'DO1', 'output'),
    'PD14': ('g', 'DO2', 'output'), 'PD15': ('g', 'DO3', 'output'),
}
for i in range(9):
    LEFT[f'PE{7 + i}'] = ('g', f'DI{i}', 'input')
for i in range(6):
    LEFT[f'PD{i}'] = ('g', f'FAULT{i}', 'input')

RIGHT = {
    'PA0': ('g', 'HSC0', 'input'), 'PA1': ('g', 'HSC1', 'input'), 'PA2': None, 'PA3': None,
    'PA4': ('g', 'STM32_DAC1', 'output'), 'PA5': ('g', 'STM32_DAC2', 'output'),
    'PA6': ('g', 'HSC2', 'input'), 'PA7': None, 'PA8': None,
    'PA9': ('g', 'PA9_U1TX', 'output'), 'PA10': ('g', 'PA10_U1RX', 'input'),
    'PA11': None, 'PA12': None, 'PA13': ('g', 'SWDIO', 'bidirectional'), 'PA14': ('g', 'SWCLK', 'input'), 'PA15': None,
    'PB0': None, 'PB1': None, 'PB2': ('g', 'BOOT1', 'input'), 'PB3': None, 'PB4': None, 'PB5': None,
    'PB6': None, 'PB7': None, 'PB8': None, 'PB9': None,
    'PB10': ('g', 'TX', 'output'), 'PB11': ('g', 'RX', 'input'), 'PB12': ('g', 'DIR', 'output'),
    'PB13': ('g', 'ETH_SCK', 'output'), 'PB14': ('g', 'ETH_MISO', 'input'), 'PB15': ('g', 'ETH_MOSI', 'output'),
    'PC0': ('g', 'AI_I_ADC', 'input'), 'PC1': ('g', 'AI_V_ADC', 'input'), 'PC2': ('g', 'PT100_ADC', 'input'),
    'PC3': ('g', '24V_SENSE_ADC', 'input'), 'PC4': ('g', 'PT100_VREF', 'input'), 'PC5': None,
    'PC6': ('g', 'RL0', 'output'), 'PC7': ('g', 'RL1', 'output'), 'PC8': ('g', 'RL2', 'output'),
    'PC9': ('g', 'RL3', 'output'), 'PC10': ('g', 'RL4', 'output'), 'PC11': ('g', 'RL5', 'output'),
    'PC12': None, 'PC13': None, 'PC14': ('l', 'LSE_IN'), 'PC15': ('l', 'LSE_OUT'),
}


def attach(pt, spec, rot):
    if spec is None:
        nc(pt)
    elif spec[0] == 'l':
        label(spec[1], pt, rot)
    else:
        glabel(spec[1], pt, rot, spec[2])


STUB = 5.08
for name, spec in LEFT.items():
    p = U.p('@' + name)
    q = (g(p[0] - STUB), p[1])
    if spec is None:
        nc(p)
    else:
        wire(p, q)
        attach(q, spec, 180)
for name, spec in RIGHT.items():
    p = U.p('@' + name)
    q = (g(p[0] + STUB), p[1])
    if spec is None:
        nc(p)
    else:
        wire(p, q)
        attach(q, spec, 0)

# VREF+ / VREF- on the left
p = U.p('@VREF+')
q = (g(p[0] - 10.16), p[1])
wire(p, q)
power('+3.3VA', q, 90)
p = U.p('@VREF-')
q = (g(p[0] - 5.08), p[1])
wire(p, q)
power('GND', q, 270)
nc(U.p('73'))

# top supply pins
top = U.p('11')[1]
bus_y = g(top - 5.08)
vdd = [U.p(n) for n in ('11', '28', '50', '75', '100')]
for pt in vdd:
    wire(pt, (pt[0], bus_y))
for a, b in zip(vdd, vdd[1:]):
    wire((a[0], bus_y), (b[0], bus_y))
for pt in vdd[1:-1]:
    junction((pt[0], bus_y))
v33((vdd[2][0], bus_y))
junction((vdd[2][0], bus_y))
pb = U.p('6')
wire(pb, (pb[0], g(top - 10.16)), (g(pb[0] - 7.62), g(top - 10.16)))
label('VBAT', (g(pb[0] - 7.62), g(top - 10.16)), 180)
pa = U.p('22')
wire(pa, (pa[0], g(top - 10.16)))
power('+3.3VA', (pa[0], g(top - 10.16)))

# bottom ground pins
vss = U.p('10')
gnd((vss[0], g(vss[1] + 2.54)))
wire(vss, (vss[0], g(vss[1] + 2.54)))
vssa = U.p('19')
wire(vssa, (vssa[0], g(vssa[1] + 2.54)), (vss[0], g(vss[1] + 2.54)))
junction((vss[0], g(vss[1] + 2.54)))

text('STM32F103VCT6 - MCU', (152.4, 30.48), 2.0, True)


# ---------------------------------------------------------------- helpers for 2-pin vertical parts
def vpart(lib, name, ref, value, x, y, fp, rot=0):
    pt = Part(lib, name, ref, value, x, y, rot, footprint=fp)
    return pt


R_FP = 'Resistor_SMD:R_0603_1608Metric'
C_FP = 'Capacitor_SMD:C_0603_1608Metric'

# ---------------------------------------------------------------- HSE
rect((22.86, 22.86), (101.6, 73.66))
text('HSE 8 MHz (PLL x9 = 72 MHz)', (25.4, 25.4), 1.5, True)
text('CL = 18 pF kristal: C = 2 x (CL - Cstray)\n= 2 x (18 - 10) = 16 pF -> 15 pF (Cstray ~10 pF: DS5792 Rev 13, s.60)\nKristal ve kapasiteler OSC_IN/OSC_OUT pinlerine en yakin yerde.',
     (25.4, 60.96))
Y1 = Part('Device', 'Crystal', 'Y201', '8MHz', 60.96, 40.64, 0, footprint='Crystal:Crystal_SMD_HC49-SD')
Y1.ref_at = (60.96, 35.56, None)
Y1.val_at = (60.96, 45.72, None)
a, b = Y1.p('1'), Y1.p('2')
C1 = vpart('Device', 'C', 'C210', '15p', a[0], g(a[1] + 10.16), C_FP)
C2 = vpart('Device', 'C', 'C211', '15p', b[0], g(b[1] + 10.16), C_FP)
C1.ref_at = (a[0] - 2.54, C1.y - 1.27, 'right')
C1.val_at = (a[0] - 2.54, C1.y + 1.27, 'right')
wire(a, C1.p('1'))
wire(b, C2.p('1'))
gnd(C1.p('2'))
gnd(C2.p('2'))
wire(a, (g(a[0] - 10.16), a[1]))
label('HSE_IN', (g(a[0] - 10.16), a[1]), 180)
wire(b, (g(b[0] + 10.16), b[1]))
label('HSE_OUT', (g(b[0] + 10.16), b[1]), 0)
junction(a)
junction(b)

# ---------------------------------------------------------------- LSE
rect((22.86, 78.74), (101.6, 129.54))
text('LSE 32.768 kHz (RTC)', (25.4, 81.28), 1.5, True)
text('F103 LSE surucusu zayif: CL = 6-7 pF kristal sec (12.5 pF baslamayabilir).\nC = 2 x (7 - 3) = 8 pF -> 8.2 pF. Kisa iz, GND ile cevrele,\naltindan sinyal gecirme.',
     (25.4, 116.84))
Y2 = Part('Device', 'Crystal', 'Y202', '32.768kHz CL=7pF', 60.96, 96.52, 0,
          footprint='Crystal:Crystal_SMD_3215-2Pin_3.2x1.5mm')
Y2.ref_at = (60.96, 91.44, None)
Y2.val_at = (60.96, 101.6, None)
a, b = Y2.p('1'), Y2.p('2')
C3 = vpart('Device', 'C', 'C212', '8.2p', a[0], g(a[1] + 10.16), C_FP)
C4 = vpart('Device', 'C', 'C213', '8.2p', b[0], g(b[1] + 10.16), C_FP)
C3.ref_at = (a[0] - 2.54, C3.y - 1.27, 'right')
C3.val_at = (a[0] - 2.54, C3.y + 1.27, 'right')
wire(a, C3.p('1'))
wire(b, C4.p('1'))
gnd(C3.p('2'))
gnd(C4.p('2'))
wire(a, (g(a[0] - 10.16), a[1]))
label('LSE_IN', (g(a[0] - 10.16), a[1]), 180)
wire(b, (g(b[0] + 10.16), b[1]))
label('LSE_OUT', (g(b[0] + 10.16), b[1]), 0)
junction(a)
junction(b)

# ---------------------------------------------------------------- VBAT
rect((22.86, 134.62), (101.6, 190.5))
text('RTC PIL YUVASI (CR2032) / VBAT', (25.4, 137.16), 1.5, True)
text('BAT54C: kart beslemedeyken VBAT +3V3 hattindan beslenir,\npil harcanmaz ve pile ters akim gitmez.\nPC13-PC15 VBAT alanindadir: cikis olarak surulmez.',
     (25.4, 177.8))
BT = Part('Device', 'Battery_Cell', 'BT201', 'CR2032', 38.1, 162.56, 0,
          footprint='Battery:BatteryHolder_Keystone_3034_1x20mm')
BT.ref_at = (40.64, 160.02, 'left')
BT.val_at = (40.64, 162.56, 'left')
D1 = Part('Diode', 'BAT54C', 'D201', 'BAT54C', 63.5, 149.86, 0, footprint='Package_TO_SOT_SMD:SOT-23')
D1.ref_at = (63.5, 143.51, None)
D1.val_at = (63.5, 146.05, None)
bp = BT.p('1')
wire(bp, (bp[0], D1.p('1')[1]), D1.p('1'))
gnd(BT.p('2'))
p2 = D1.p('2')
wire(p2, (g(p2[0] + 5.08), p2[1]))
v33((g(p2[0] + 5.08), p2[1]))
p3 = D1.p('3')
C5 = vpart('Device', 'C', 'C214', '100n', p3[0], g(p3[1] + 8.89), C_FP)
wire(p3, C5.p('1'))
gnd(C5.p('2'))
node = (p3[0], g(p3[1] + 2.54))
junction(node)
mid = (g(node[0] + 12.7), node[1])
wire(node, mid, (g(node[0] + 20.32), node[1]))
power('PWR_FLAG', mid)
junction(mid)
label('VBAT', (g(node[0] + 20.32), node[1]), 0)

# ---------------------------------------------------------------- decoupling
rect((279.4, 22.86), (406.4, 73.66))
text('BESLEME DEKUPLAJI', (281.94, 25.4), 1.5, True)
text('Her VDD pinine bir 100n, pinin dibine. VDDA/VREF+ ferrit ile ayrilir.', (281.94, 66.04))
x = 297.18
for i, val in enumerate(['100n', '100n', '100n', '100n', '100n', '4.7u']):
    c = vpart('Device', 'C', f'C{201 + i}', val, x, 45.72, C_FP if val == '100n' else 'Capacitor_SMD:C_0805_2012Metric')
    v33(c.p('1'))
    gnd(c.p('2'))
    if i == 0:
        for pin in ('1', '2'):
            cp = c.p(pin)
            wire(cp, (g(cp[0] - 10.16), cp[1]))
            power('PWR_FLAG', (g(cp[0] - 10.16), cp[1]))
    x = g(x + 10.16)
FB = vpart('Device', 'FerriteBead', 'FB201', '600R@100MHz', 363.22, 45.72, 'Inductor_SMD:L_0603_1608Metric')
v33(FB.p('1'))
wire(FB.p('2'), (FB.p('2')[0], g(FB.p('2')[1] + 2.54)), (373.38, g(FB.p('2')[1] + 2.54)), (383.54, g(FB.p('2')[1] + 2.54)))
fa = (FB.p('2')[0], g(FB.p('2')[1] + 2.54))
for i, (val, fp) in enumerate([('1u', C_FP), ('100n', C_FP)]):
    cx = g(373.38 + i * 10.16)
    c = vpart('Device', 'C', f'C{207 + i}', val, cx, g(fa[1] + 3.81 + 2.54), fp)
    wire((cx, fa[1]), c.p('1'))
    gnd(c.p('2'))
junction((373.38, fa[1]))
power('+3.3VA', (383.54, fa[1]))
wire((383.54, fa[1]), (393.7, fa[1]))
pf = power('PWR_FLAG', (393.7, fa[1]))
junction((383.54, fa[1]))

# ---------------------------------------------------------------- SWD (moved)
rect((279.4, 81.28), (406.4, 142.24))
text('SWD / BOOT1 / RESET', (281.94, 83.82), 1.5, True)
text('SWD baglantisi (J303), BOOT1 pull-down (R320), RESET/BOOT butonlari\nve NRST 100n PLC_Programlama sayfasindadir.\nNRST, BOOT0, BOOT1, SWDIO, SWCLK global etiketle baglanir.\nPB3 (SWO) kullanilmiyor.', (281.94, 91.44))

# ---------------------------------------------------------------- 24V sense
rect((279.4, 147.32), (406.4, 210.82))
text('24V BESLEME IZLEME (guc kesintisi algilama)', (281.94, 149.86), 1.5, True)
text('24V -> 2.18 V, 33V -> 3.0 V. ADC analog watchdog ile 24V dusunce\nretain veriler kaydedilir. Hat ters polarite diyotundan once\nalindigi icin BAV99 negatif gerilimi de keser.',
     (281.94, 198.12))
glabel('24V_SENSE', (309.88, 168.91), 90, 'input')
RA = vpart('Device', 'R', 'R202', '100k', 309.88, 176.53, R_FP)
wire((309.88, 168.91), RA.p('1'))
RB = vpart('Device', 'R', 'R203', '10k', 309.88, 184.15, R_FP)
gnd(RB.p('2'))
n = RA.p('2')
junction(n)
CS = vpart('Device', 'C', 'C215', '100n', 325.12, g(n[1] + 3.81), C_FP)
gnd(CS.p('2'))
DC = Part('Diode', 'BAV99', 'D202', 'BAV99', 342.9, g(n[1] - 5.08), 0, footprint='Package_TO_SOT_SMD:SOT-23')
DC.ref_at = (342.9, g(n[1] - 11.43), None)
DC.val_at = (342.9, g(n[1] - 8.89), None)
gnd(DC.p('1'))
wire(DC.p('2'), (g(DC.p('2')[0] + 2.54), DC.p('2')[1]))
v33((g(DC.p('2')[0] + 2.54), DC.p('2')[1]))
wire(n, CS.p('1'), DC.p('3'), (365.76, n[1]))
junction(CS.p('1'))
junction(DC.p('3'))
glabel('24V_SENSE_ADC', (365.76, n[1]), 0, 'output')

# ---------------------------------------------------------------- status / run-stop
DX, DY = -256.54, 7.62


def sp(x, y):
    return (g(x + DX), g(y + DY))


rect(sp(279.4, 215.9), sp(408.94, 269.24))
text('DURUM LEDLERI VE RUN/STOP', sp(281.94, 218.44), 1.5, True)
text('RUN_STOP:\nHIGH (acik/kopuk) = STOP\nLOW = RUN (fail-safe)', sp(375.92, 238.76))
for i, (lbl, color, x) in enumerate((('RUN_LED', 'Yesil', 294.64), ('ERR_LED', 'Kirmizi', 314.96))):
    r = vpart('Device', 'R', f'R{204 + i}', '1k', *sp(x, 233.68), R_FP)
    label(lbl, r.p('1'), 90)
    led = Part('Device', 'LED', f'D{203 + i}', color, *sp(x, 245.11), 90, footprint='LED_SMD:LED_0603_1608Metric')
    led.ref_at = (*sp(x + 7.62, 243.84), None)
    led.val_at = (*sp(x + 7.62, 246.38), None)
    wire(r.p('2'), led.p('2'))
    gnd(led.p('1'))
RP = vpart('Device', 'R', 'R206', '10k', *sp(340.36, 233.68), R_FP)
v33(RP.p('1'))
SW = Part('Switch', 'SW_SPDT', 'SW201', 'RUN/STOP', *sp(342.9, 252.73), 90,
          footprint='Button_Switch_THT:SW_Slide_SPDT_Straight_CK_OS102011MS2Q')
SW.ref_at = (*sp(353.06, 251.46), None)
SW.val_at = (*sp(353.06, 254.0), None)
sn = RP.p('2')
wire(sn, SW.p('1'))
junction(sn)
wire(sn, sp(355.6, 237.49), sp(365.76, 237.49))
label('RUN_STOP', sp(365.76, 237.49), 0)
CD = vpart('Device', 'C', 'C216', '100n', *sp(355.6, 241.3), C_FP)
junction(sp(355.6, 237.49))
gnd(CD.p('2'))
gnd(SW.p('2'))
nc(SW.p('3'))

# ---------------------------------------------------------------- notes
text('PIN NOTLARI\n'
     '- HSC0..2: H11L1 cikisi ters; giris aktifken MCU LOW gorur, dusen kenar sayilir.\n'
     '- HSC0/HSC1 = TIM2 CH1/CH2 (enkoder modu), HSC2 = TIM3 CH1 (harici saat).\n'
     '- DO0..DO3 = TIM4 CH1..4 (tam remap) PWM; PC817 nedeniyle birkac kHz ile sinirli.\n'
     '- FAULT0..5 aktif-dusuk. DI0..8 = GPIOE[15:7].\n'
     '- PA9/PA10 = USART1 (ROM bootloader), RS-485 = USART3 (PB10/PB11), yon PB12.\n'
     '- Ethernet (W5500): SPI2 PB13/14/15, CS = PD8 (yazilim, PB12 RS-485 yonu), INT = PD9, RST = PD7.\n'
     '- PT100_VREF: analog sayfadaki VREF etiketi bu isimle global yapilmali.\n'
     '- Rezerve: PB6/PB7 I2C1 (FRAM), PA11/PA12 dahili USB.',
     (22.86, 200.66))

# ---------------------------------------------------------------- write
title = [S('title_block'), [S('title'), 'MCU (STM32F103VCT6), Saat ve RTC Pili'], [S('date'), '2026-12-01'],
         [S('rev'), 'v2'], [S('comment'), 1, 'Etiket isimleri Guc / Haberlesme / IO sayfalariyla eslesir']]
lib = [S('lib_symbols')] + list(lib_syms.values())
doc = [S('kicad_sch'), [S('version'), 20260306], [S('generator'), 'eeschema'], [S('generator_version'), '10.0'],
       [S('uuid'), ROOT_UUID], [S('paper'), 'A3'], title, lib]
for it in items:
    doc.append(it.emit())
doc += other
doc.append([S('sheet_instances'), [S('path'), '/', [S('page'), '1']]])
doc.append([S('embedded_fonts'), S('no')])
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, PROJECT + '.kicad_sch'), 'w', encoding='utf-8', newline='\n') as f:
    f.write(sexp.dump(doc) + '\n')
pro = os.path.join(OUT, PROJECT + '.kicad_pro')
if not os.path.exists(pro):
    with open(pro, 'w', encoding='utf-8') as f:
        json.dump({'meta': {'filename': PROJECT + '.kicad_pro', 'version': 3}}, f, indent=2)
print('ok', len(items), 'symbols', len(other), 'items')

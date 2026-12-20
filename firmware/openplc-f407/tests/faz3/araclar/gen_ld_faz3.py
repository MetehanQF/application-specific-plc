"""Faz 3 zamanlama test projelerini uretir (gen_ld_faz3) (orijinal projeye dokunmaz).

Kullanim: python -I gen_ld.py <iskelet_proje> <cikis_klasoru> [proje_adi ...]
Her proje: pous/programs/main.ld + pin-mapping (4 DI, 4 DO) + project.json (gorev araligi).
"""
import copy, json, os, shutil, sys

SKEL, OUT = sys.argv[1], sys.argv[2]
BOARD = 'STM32F407 Discovery Timing (SWD)'
STATS = [('PE11', 'st_exec_last'), ('PE12', 'st_exec_max'), ('PE13', 'st_int_min'), ('PE14', 'st_int_max'),
         ('PD8', 'st_late'), ('PD9', 'st_scans'), ('PD10', 'st_exec_avg')]
DIN = [('PA0', 'a'), ('PE7', 'b'), ('PE8', 'c'), ('PE9', 'd')]
DOUT = [('PD12', 'q0'), ('PD13', 'q1'), ('PD14', 'q2'), ('PD15', 'q3')]

_nid = [1000]
def nid():
    _nid[0] += 1
    return str(_nid[0])

def H(hid, side, typ, x=0, y=0):
    return {'glbPosition': {'x': x, 'y': y}, 'relPosition': {'x': 0, 'y': 0}, 'id': hid,
            'position': side, 'type': typ, 'isConnectable': False}

def node(nid_, typ, x, data):
    return {'id': nid_, 'type': typ, 'position': {'x': x, 'y': 40}, 'draggable': True, 'selectable': True,
            'data': data}

class Rung:
    def __init__(self, idx):
        self.id = f'rung_main_{idx}'
        self.nodes, self.edges, self.x, self.row = [], [], 0, 0
        lh = H('left-rail', 'right', 'source')
        self.L = node(f'left-rail-{self.id}', 'powerRail', 0,
                      {'handles': [lh], 'inputHandles': [], 'outputHandles': [lh], 'outputConnector': lh,
                       'variant': 'left', 'numericId': nid()})
        rh = H('right-rail', 'left', 'target')
        self.R = node(f'right-rail-{self.id}', 'powerRail', 900,
                      {'handles': [rh], 'inputHandles': [rh], 'outputHandles': [], 'inputConnector': rh,
                       'variant': 'right', 'numericId': nid()})
        self.nodes += [self.L, self.R]

    def edge(self, s, sh, t, th):
        self.edges.append({'id': f'e_{s}_{t}_{sh}_{th}', 'source': s, 'sourceHandle': sh, 'target': t,
                           'targetHandle': th})

    def _io(self, prefix, typ, name, variant):
        self.x += 110
        i, o = H('input', 'left', 'target'), H('output', 'right', 'source')
        n = node(f'{prefix}_{self.id}_{len(self.nodes)}', typ, self.x,
                 {'_row': self.row, 'handles': [i, o], 'inputHandles': [i], 'outputHandles': [o], 'inputConnector': i,
                  'outputConnector': o, 'variant': variant, 'numericId': nid(), 'executionOrder': 0,
                  'variable': {'name': name, 'type': {'definition': 'base-type', 'value': 'BOOL'}}})
        self.nodes.append(n)
        return n['id']

    def contact(self, name, variant='default'):
        return self._io('CONTACT', 'contact', name, variant)

    def coil(self, name, variant='default'):
        return self._io('COIL', 'coil', name, variant)

    def parallel(self, kind):
        self.x += 40
        if kind == 'open':
            hs = [H('input', 'left', 'target'), H('output', 'right', 'source'), H('output-down', 'bottom', 'source'),
                  H('input-top', 'top', 'target')]
            ins, outs, pin, pout = [hs[0], hs[3]], [hs[1], hs[2]], hs[3], hs[2]
        else:
            hs = [H('input', 'left', 'target'), H('output', 'right', 'source'), H('input-down', 'bottom', 'target'),
                  H('output-top', 'top', 'source')]
            ins, outs, pin, pout = [hs[0], hs[2]], [hs[1], hs[3]], hs[2], hs[3]
        n = node(f'PARALLEL_{kind}_{self.id}_{len(self.nodes)}', 'parallel', self.x,
                 {'handles': hs, 'inputHandles': ins, 'outputHandles': outs, 'inputConnector': hs[0],
                  'outputConnector': hs[1], 'parallelInputConnector': pin, 'parallelOutputConnector': pout,
                  'type': kind, 'variable': {'name': ''}, 'numericId': nid(), 'executionOrder': 0})
        n['draggable'] = n['selectable'] = False
        self.nodes.append(n)
        return n['id']

    def block(self, inst, fb, inputs, outputs, wired_in=None):
        """inputs/outputs: [(name, type)]; wired_in: {input: literal_or_var} for variable-fed inputs."""
        self.x += 150
        ih = [H(n, 'left', 'target') for n, _ in inputs]
        oh = [H(n, 'right', 'source') for n, _ in outputs]
        bid = f'BLOCK_{self.id}_{len(self.nodes)}'
        variables = ([{'name': n, 'class': 'input', 'type': {'definition': 'base-type', 'value': t}} for n, t in inputs]
                     + [{'name': n, 'class': 'output', 'type': {'definition': 'base-type', 'value': t}}
                        for n, t in outputs])
        conn = [{'handleId': k, 'type': 'input', 'variable': {'name': v}} for k, v in (wired_in or {}).items()]
        self.nodes.append(node(bid, 'block', self.x, {
            'handles': ih + oh, 'inputHandles': ih, 'outputHandles': oh, 'inputConnector': ih[0],
            'outputConnector': oh[0], 'numericId': nid(), 'executionOrder': 0, 'executionControl': False,
            'lockExecutionControl': False, 'connectedVariables': conn,
            'variant': {'name': fb, 'type': 'function-block', 'variables': variables},
            'variable': {'name': inst, 'type': {'definition': 'derived', 'value': fb}}}))
        types = dict(inputs)
        for k, v in (wired_in or {}).items():
            self.var_in(v, bid, k, types[k])
        self.x += BLOCK_W + 80
        return bid

    def var_in(self, name, bid, handle, typ):
        o = H('output', 'right', 'source')
        vid = f'VARIABLE_{self.id}_{len(self.nodes)}'
        self.nodes.append(node(vid, 'variable', 0,
                               {'handles': [o], 'inputHandles': [], 'outputHandles': [o], 'outputConnector': o,
                                'numericId': nid(), 'variable': {'name': name}, 'executionOrder': 0,
                                'variant': 'input',
                                'block': {'id': bid, 'handleId': handle, 'variableType': {
                                    'name': handle, 'class': 'input',
                                    'type': {'definition': 'base-type', 'value': typ}}}}))
        self.edge(vid, 'output', bid, handle)

    def var_out(self, name, bid, handle, typ):
        i = H('input', 'left', 'target')
        vid = f'VARIABLE_{self.id}_{len(self.nodes)}'
        self.nodes.append(node(vid, 'variable', 0,
                               {'handles': [i], 'inputHandles': [i], 'outputHandles': [], 'inputConnector': i,
                                'numericId': nid(), 'variable': {'name': name}, 'executionOrder': 0,
                                'variant': 'output',
                                'block': {'id': bid, 'handleId': handle, 'variableType': {
                                    'name': handle, 'class': 'output',
                                    'type': {'definition': 'base-type', 'value': typ}}}}))
        self.edge(bid, handle, vid, 'input')
        blk = next(n for n in self.nodes if n['id'] == bid)
        blk['data']['connectedVariables'].append({'handleId': handle, 'type': 'output', 'variable': {'name': name}})

    def dump(self):
        self.R['position']['x'] = self.x + 120
        for n in self.nodes:
            layout(n, self.nodes)
        return {'id': self.id, 'comment': '', 'defaultBounds': [300, 100], 'reactFlowViewport': [900, 160],
                'nodes': self.nodes, 'edges': self.edges, 'selectedNodes': [], 'handleBranches': []}

BLOCK_W = 66
SIZES = {'powerRail': (3, 40), 'contact': (24, 24), 'coil': (28, 24), 'variable': (80, 32), 'parallel': (4, 2)}
PAR_REL = {'input': (0, 1), 'output': (4, 1), 'output-down': (2, 2), 'input-down': (2, 2),
           'input-top': (2, 0), 'output-top': (2, 0)}

def layout(n, nodes):
    # Geometry the ladder editor itself uses (constants.tsx): power line at y=50, block pins every 40 px.
    t, d = n['type'], n['data']
    row = d.pop('_row', 0)
    if t == 'block':
        rows = max(len(d['inputHandles']), len(d['outputHandles']))
        w, h = BLOCK_W, 36 + 40 * (rows - 1) + 24
        n['position']['y'] = 14
    else:
        w, h = SIZES[t]
        n['position']['y'] = {'powerRail': 30, 'parallel': 49, 'variable': 0}.get(t, 38 + 90 * row)
    if t == 'variable':
        blk = next(b for b in nodes if b['id'] == d['block']['id'])
        handles = blk['data']['inputHandles' if d['variant'] == 'input' else 'outputHandles']
        idx = [x['id'] for x in handles].index(d['block']['handleId'])
        bx = blk['position']['x']
        n['position'] = {'x': bx - 110 if d['variant'] == 'input' else bx + BLOCK_W + 30, 'y': 14 + 36 + 40 * idx - 16}
    n['width'], n['height'], n['measured'] = w, h, {'width': w, 'height': h}
    x0, y0 = n['position']['x'], n['position']['y']
    for k, hd in enumerate(d.get('handles', [])):
        if t == 'block':
            ins = [x['id'] for x in d['inputHandles']]
            rel = (0, 36 + 40 * ins.index(hd['id'])) if hd['type'] == 'target' else (
                w, 36 + 40 * [x['id'] for x in d['outputHandles']].index(hd['id']))
        elif t == 'parallel':
            rel = PAR_REL[hd['id']]
        elif t == 'powerRail':
            rel = (3, 20)
        elif t == 'variable':
            rel = (0, 16) if hd['type'] == 'target' else (80, 16)
        else:
            rel = (0, 12) if hd['type'] == 'target' else (w, 12)
        hd['relPosition'] = {'x': rel[0], 'y': rel[1]}
        hd['glbPosition'] = {'x': x0 + rel[0], 'y': y0 + rel[1]}

def L(r): return r.L['id'], 'left-rail'
def Rr(r): return r.R['id'], 'right-rail'

def series(r, items, end_coil, coil_variant='default'):
    """items: list of (name, contact_variant). Builds L -> contacts -> coil -> R."""
    prev, ph = L(r)
    for name, v in items:
        c = r.contact(name, v)
        r.edge(prev, ph, c, 'input')
        prev, ph = c, 'output'
    k = r.coil(end_coil, coil_variant)
    r.edge(prev, ph, k, 'input')
    r.edge(k, 'output', *Rr(r))

def or_then(r, upper, lower, tail, end_coil):
    """(upper OR lower) AND tail -> coil. upper/lower/tail: [(name, variant)]."""
    po = r.parallel('open')
    r.edge(*L(r), po, 'input')
    x0 = r.x
    def chain(items, sh, row):
        r.x, r.row = x0, row
        prev, ph = po, sh
        for name, v in items:
            c = r.contact(name, v)
            r.edge(prev, ph, c, 'input')
            prev, ph = c, 'output'
        return prev
    up = chain(upper, 'output', 0)
    x_up = r.x
    lo = chain(lower, 'output-down', 1)
    r.x, r.row = max(x_up, r.x), 0
    pc = r.parallel('close')
    r.edge(up, 'output', pc, 'input')
    r.edge(lo, 'output', pc, 'input-down')
    prev, ph = pc, 'output'
    for name, v in tail:
        c = r.contact(name, v)
        r.edge(prev, ph, c, 'input')
        prev, ph = c, 'output'
    k = r.coil(end_coil)
    r.edge(prev, ph, k, 'input')
    r.edge(k, 'output', *Rr(r))

def fb_rung(r, inst, fb, ins, outs, en_contacts, coil_name, wired=None, extra_out=None):
    prev, ph = L(r)
    for name, v in en_contacts:
        c = r.contact(name, v)
        r.edge(prev, ph, c, 'input')
        prev, ph = c, 'output'
    b = r.block(inst, fb, ins, outs, wired)
    r.edge(prev, ph, b, ins[0][0])
    k = r.coil(coil_name)
    r.edge(b, outs[0][0], k, 'input')
    r.edge(k, 'output', *Rr(r))
    # The editor keeps a variable node on every block output that has no coil; unnamed when unused.
    otypes = dict(outs)
    for handle, _ in outs[1:]:
        r.var_out((extra_out or {}).get(handle, ''), b, handle, otypes[handle])

TON_IO = ([('IN', 'BOOL'), ('PT', 'TIME')], [('Q', 'BOOL'), ('ET', 'TIME')])
CTU_IO = ([('CU', 'BOOL'), ('R', 'BOOL'), ('PV', 'INT')], [('Q', 'BOOL'), ('CV', 'INT')])
CTD_IO = ([('CD', 'BOOL'), ('LD', 'BOOL'), ('PV', 'INT')], [('Q', 'BOOL'), ('CV', 'INT')])
CTUD_IO = ([('CU', 'BOOL'), ('CD', 'BOOL'), ('R', 'BOOL'), ('LD', 'BOOL'), ('PV', 'INT')],
           [('QU', 'BOOL'), ('QD', 'BOOL'), ('CV', 'INT')])
TRIG_IO = ([('CLK', 'BOOL')], [('Q', 'BOOL')])

def proj_logic():
    rs = [Rung(i) for i in range(4)]
    series(rs[0], [('a', 'default'), ('b', 'default')], 'q0')                    # AND
    or_then(rs[1], [('a', 'default')], [('b', 'default')], [], 'q1')             # OR
    series(rs[2], [('a', 'negated')], 'q2')                                      # NOT
    or_then(rs[3], [('a', 'default'), ('b', 'negated')], [('c', 'default')], [('d', 'negated')], 'q3')
    return rs, {}

def proj_setreset():
    rs = [Rung(i) for i in range(4)]
    series(rs[0], [('a', 'default')], 'q0', 'set')                               # SET
    series(rs[1], [('b', 'default')], 'q0', 'reset')                             # RESET
    or_then(rs[2], [('c', 'default')], [('q1', 'default')], [('d', 'negated')], 'q1')  # START/STOP seal-in
    series(rs[3], [('a', 'default'), ('c', 'default')], 'q2')                    # 2 inputs -> output
    return rs, {}

def proj_edges():
    rs = [Rung(i) for i in range(6)]
    series(rs[0], [('a', 'risingEdge')], 'q0', 'set')                            # P contact
    series(rs[1], [('a', 'fallingEdge')], 'q1', 'set')                           # N contact
    fb_rung(rs[2], 'RT0', 'R_TRIG', *TRIG_IO, [('b', 'default')], 'q2')          # R_TRIG block -> pulse
    fb_rung(rs[3], 'FT0', 'F_TRIG', *TRIG_IO, [('b', 'default')], 'q3')          # F_TRIG block -> pulse
    series(rs[4], [('d', 'default')], 'q0', 'reset')
    series(rs[5], [('d', 'default')], 'q1', 'reset')
    return rs, {'RT0': 'R_TRIG', 'FT0': 'F_TRIG'}

def proj_timers():
    rs = [Rung(i) for i in range(4)]
    fb_rung(rs[0], 'TON0', 'TON', *TON_IO, [('a', 'default')], 'q0', {'PT': 'T#1s'})
    fb_rung(rs[1], 'TOF0', 'TOF', *TON_IO, [('b', 'default')], 'q1', {'PT': 'T#1s'})
    fb_rung(rs[2], 'TP0', 'TP', *TON_IO, [('c', 'default')], 'q2', {'PT': 'T#1s'})
    fb_rung(rs[3], 'TON1', 'TON', *TON_IO, [('d', 'default')], 'q3', {'PT': 'T#50ms'})
    return rs, {'TON0': 'TON', 'TOF0': 'TOF', 'TP0': 'TP', 'TON1': 'TON'}

def proj_counters():
    rs = [Rung(i) for i in range(3)]
    fb_rung(rs[0], 'CTU0', 'CTU', *CTU_IO, [('a', 'default')], 'q0', {'R': 'd', 'PV': '3'})
    fb_rung(rs[1], 'CTD0', 'CTD', *CTD_IO, [('b', 'default')], 'q1', {'LD': 'd', 'PV': '3'})
    fb_rung(rs[2], 'CTUD0', 'CTUD', *CTUD_IO, [('a', 'default')], 'q2',
            {'CD': 'b', 'R': 'd', 'LD': 'c', 'PV': '2'}, {'QD': 'q3'})
    return rs, {'CTU0': 'CTU', 'CTD0': 'CTD', 'CTUD0': 'CTUD'}

def proj_onboard_timers():
    """Yalnizca kart ustu: PA0 butonu (a) ve 4 LED. Harici kablo yok."""
    rs = [Rung(i) for i in range(6)]
    fb_rung(rs[0], 'TON0', 'TON', *TON_IO, [('a', 'default')], 'q0', {'PT': 'T#2s'})
    fb_rung(rs[1], 'TOF0', 'TOF', *TON_IO, [('a', 'default')], 'q1', {'PT': 'T#2s'})
    fb_rung(rs[2], 'TP0', 'TP', *TON_IO, [('a', 'default')], 'q2', {'PT': 'T#2s'})
    fb_rung(rs[3], 'TBLINK_A', 'TON', *TON_IO, [('blink_b', 'negated')], 'blink', {'PT': 'T#480ms'})
    fb_rung(rs[4], 'TBLINK_B', 'TON', *TON_IO, [('blink', 'default')], 'blink_b', {'PT': 'T#480ms'})
    series(rs[5], [('blink', 'default')], 'q3')
    return rs, {'TON0': 'TON', 'TOF0': 'TOF', 'TP0': 'TP', 'TBLINK_A': 'TON', 'TBLINK_B': 'TON'}, {
        'din': [('PA0', 'a')], 'locals': ['blink', 'blink_b']}

def proj_fast_counters():
    """PV=10, CV degiskenlere bagli: debug ekraninda sayim gorulur, 10. darbede LED yanar."""
    rs = [Rung(i) for i in range(3)]
    fb_rung(rs[0], 'CTU0', 'CTU', *CTU_IO, [('a', 'default')], 'q0', {'R': 'd', 'PV': '10'}, {'CV': 'cv_ctu'})
    fb_rung(rs[1], 'CTD0', 'CTD', *CTD_IO, [('b', 'default')], 'q1', {'LD': 'd', 'PV': '10'}, {'CV': 'cv_ctd'})
    fb_rung(rs[2], 'CTUD0', 'CTUD', *CTUD_IO, [('a', 'default')], 'q2',
            {'CD': 'b', 'R': 'd', 'LD': 'c', 'PV': '10'}, {'QD': 'q3', 'CV': 'cv_ctud'})
    return rs, {'CTU0': 'CTU', 'CTD0': 'CTD', 'CTUD0': 'CTUD'}, {
        'locals': [('cv_ctu', 'INT'), ('cv_ctd', 'INT'), ('cv_ctud', 'INT')]}

def proj_a_minimal():
    """A: en kucuk program - tek kontak, tek bobin."""
    r = Rung(0)
    series(r, [('a', 'default')], 'q0')
    return [r], {}, {'din': [('PA0', 'a')]}

def proj_b_medium():
    """B: orta - seri/paralel kontaklar, TON/TOF/TP, CTU/CTD, flasor."""
    rs = [Rung(k) for k in range(11)]
    fb_rung(rs[0], 'TON0', 'TON', *TON_IO, [('a', 'default')], 'q0', {'PT': 'T#2s'})
    fb_rung(rs[1], 'TOF0', 'TOF', *TON_IO, [('a', 'default')], 'q1', {'PT': 'T#2s'})
    fb_rung(rs[2], 'TP0', 'TP', *TON_IO, [('a', 'default')], 'm_tp', {'PT': 'T#2s'})
    fb_rung(rs[3], 'TBLINK_A', 'TON', *TON_IO, [('blink_b', 'negated')], 'blink', {'PT': 'T#480ms'})
    fb_rung(rs[4], 'TBLINK_B', 'TON', *TON_IO, [('blink', 'default')], 'blink_b', {'PT': 'T#480ms'})
    fb_rung(rs[5], 'CTU0', 'CTU', *CTU_IO, [('a', 'default')], 'm_ctu', {'R': 'm_rst', 'PV': '5'}, {'CV': 'cv_u'})
    fb_rung(rs[6], 'CTD0', 'CTD', *CTD_IO, [('blink', 'default')], 'm_ctd', {'LD': 'm_rst', 'PV': '100'}, {'CV': 'cv_d'})
    or_then(rs[7], [('m_tp', 'default')], [('m_ctu', 'default')], [('m_rst', 'negated')], 'q2')
    or_then(rs[8], [('blink', 'default'), ('a', 'negated')], [('m_ctd', 'default')], [], 'q3')
    series(rs[9], [('q0', 'default'), ('q1', 'default'), ('m_ctu', 'default')], 'm_rst')
    series(rs[10], [('a', 'default'), ('blink', 'default')], 'm_and')
    return rs, {'TON0': 'TON', 'TOF0': 'TOF', 'TP0': 'TP', 'TBLINK_A': 'TON', 'TBLINK_B': 'TON', 'CTU0': 'CTU',
                'CTD0': 'CTD'}, {'din': [('PA0', 'a')],
                                 'locals': ['blink', 'blink_b', 'm_tp', 'm_ctu', 'm_ctd', 'm_rst', 'm_and',
                                            ('cv_u', 'INT'), ('cv_d', 'INT')]}

def proj_c_stress(n=60):
    """C: stres - n TON + n CTU + 2n mantik rung'i (zincirleme), toplam 4n rung."""
    rs, fbs, loc = [], {}, []
    k = 0
    def new():
        nonlocal k
        r = Rung(k)
        k += 1
        rs.append(r)
        return r
    for i in range(n):
        fb_rung(new(), f'TON_{i}', 'TON', *TON_IO, [('a' if i == 0 else f'x{i - 1}', 'default')], f't{i}',
                {'PT': f'T#{20 * (i % 5 + 1)}ms'})
        fb_rung(new(), f'CTU_{i}', 'CTU', *CTU_IO, [(f't{i}', 'default')], f'c{i}', {'R': 'a', 'PV': '3'}, {'CV': f'cv{i}'})
        or_then(new(), [(f't{i}', 'default'), ('a', 'negated')], [(f'c{i}', 'default')], [], f'x{i}')
        series(new(), [(f'x{i}', 'default'), (f'c{i}', 'negated'), ('a', 'default')], f'y{i}')
        fbs[f'TON_{i}'] = 'TON'
        fbs[f'CTU_{i}'] = 'CTU'
        loc += [f't{i}', f'c{i}', f'x{i}', f'y{i}', (f'cv{i}', 'INT')]
    series(new(), [(f'x{n - 1}', 'default')], 'q0')
    series(new(), [(f'y{n - 1}', 'default')], 'q1')
    series(new(), [(f'c{n // 2}', 'default')], 'q2')
    series(new(), [('a', 'default')], 'q3')
    return rs, fbs, {'din': [('PA0', 'a')], 'locals': loc}

def proj_safe_state():
    """Guvenli durum: PD13 acilista yanar, PD12 yalnizca 2 s basili tutunca, PD14 3. basista, PD15 flasor,
    PD11 her zaman LOW surulen ek cikis (yuzer pencereyi olcmek icin)."""
    rs = [Rung(k) for k in range(7)]
    series(rs[0], [('a', 'negated')], 'q1')
    fb_rung(rs[1], 'TON0', 'TON', *TON_IO, [('a', 'default')], 'q0', {'PT': 'T#2s'})
    fb_rung(rs[2], 'CTU0', 'CTU', *CTU_IO, [('a', 'default')], 'q2', {'R': 'r_never', 'PV': '3'}, {'CV': 'cv_basis'})
    fb_rung(rs[3], 'TBLINK_A', 'TON', *TON_IO, [('blink_b', 'negated')], 'blink', {'PT': 'T#480ms'})
    fb_rung(rs[4], 'TBLINK_B', 'TON', *TON_IO, [('blink', 'default')], 'blink_b', {'PT': 'T#480ms'})
    series(rs[5], [('blink', 'default')], 'q3')
    series(rs[6], [('r_never', 'default')], 'q4')
    return rs, {'TON0': 'TON', 'CTU0': 'CTU', 'TBLINK_A': 'TON', 'TBLINK_B': 'TON'}, {
        'din': [('PA0', 'a')], 'dout': DOUT + [('PD11', 'q4')],
        'locals': ['blink', 'blink_b', 'r_never', ('cv_basis', 'INT')]}

PROJECTS = {
    'F3_S_GuvenliDurum': (proj_safe_state, 'T#20ms'),
    'F3_A_Minimal': (proj_a_minimal, 'T#20ms'),
    'F3_B_Orta': (proj_b_medium, 'T#20ms'),
    'F3_C_Stres': (proj_c_stress, 'T#20ms'),
}

def write_project(name, builder, interval):
    d = os.path.join(OUT, name)
    if os.path.exists(d):
        shutil.rmtree(d)
    shutil.copytree(SKEL, d, ignore=shutil.ignore_patterns('build', 'pous'))
    os.makedirs(os.path.join(d, 'pous', 'programs'))
    for sub in ('functions', 'function-blocks'):
        os.makedirs(os.path.join(d, 'pous', sub))
    pj = json.load(open(os.path.join(d, 'project.json'), encoding='utf-8'))
    pj['meta']['name'] = name
    pj['data']['configuration']['resource']['tasks'][0]['interval'] = interval
    json.dump(pj, open(os.path.join(d, 'project.json'), 'w', encoding='utf-8'), indent=2)
    cfg_p = os.path.join(d, 'devices', 'configuration.json')
    cfg = json.load(open(cfg_p, encoding='utf-8'))
    cfg['deviceBoard'] = BOARD
    cfg.setdefault('vendorScreenDataByBoard', {})[BOARD] = {}
    json.dump(cfg, open(cfg_p, 'w', encoding='utf-8'), indent=2)
    built = builder()
    rungs, fbs = built[0], built[1]
    extra = built[2] if len(built) > 2 else {}
    din = extra.get('din', DIN)
    pins = [{'pin': p, 'pinType': 'digitalInput', 'address': f'%IX0.{i}', 'alias': ''} for i, (p, _) in enumerate(din)]
    dout = extra.get('dout', DOUT)
    pins += [{'pin': p, 'pinType': 'digitalOutput', 'address': f'%QX0.{i}', 'alias': ''} for i, (p, _) in enumerate(dout)]
    pins += [{'pin': p, 'pinType': 'analogInput', 'address': f'%IW{i}', 'alias': ''} for i, (p, _) in enumerate(STATS)]
    json.dump({BOARD: pins}, open(os.path.join(d, 'devices', 'pin-mapping.json'), 'w', encoding='utf-8'), indent=2)
    hdr = ['PROGRAM main', '  VAR']
    hdr += [f'    {v} : BOOL AT %IX0.{i};' for i, (_, v) in enumerate(din)]
    hdr += [f'    {v} : BOOL AT %QX0.{i};' for i, (_, v) in enumerate(dout)]
    hdr += [f'    {v} : UINT AT %IW{i};' for i, (_, v) in enumerate(STATS)]
    hdr += [f'    {k} : {t};' for k, t in fbs.items()]
    hdr += [f'    {v} : BOOL;' if isinstance(v, str) else f'    {v[0]} : {v[1]};' for v in extra.get('locals', [])]
    hdr += ['  END_VAR', '  VAR_INPUT', '  END_VAR', '', '']
    body = json.dumps({'name': 'main', 'rungs': [r.dump() for r in rungs]}, indent=2)
    with open(os.path.join(d, 'pous', 'programs', 'main.ld'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(hdr) + body + '\nEND_PROGRAM')
    print('ok', name)

ONLY = sys.argv[3:]
for name, (builder, interval) in PROJECTS.items():
    if not ONLY or name in ONLY:
        write_project(name, builder, interval)

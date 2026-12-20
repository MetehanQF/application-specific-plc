"""FAZ 2 Ladder uretecinden FAZ 3 zamanlama projeleri ureteci olusturur (FAZ 2 dosyasi degismez).

Kullanim: python -I make_gen_faz3.py <faz2_gen_ld.py> <cikis_gen_ld_faz3.py>
"""
import sys

s = open(sys.argv[1], encoding='utf-8').read()


def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)


rep("BOARD = 'STM32F407 Discovery (SWD)'", "BOARD = 'STM32F407 Discovery Timing (SWD)'\n"
    "STATS = [('PE11', 'st_exec_last'), ('PE12', 'st_exec_max'), ('PE13', 'st_int_min'), ('PE14', 'st_int_max'),\n"
    "         ('PD8', 'st_late'), ('PD9', 'st_scans'), ('PD10', 'st_exec_avg')]")

i = s.index('PROJECTS = {')
j = s.index('}', i) + 1
s = s[:i] + '''def proj_a_minimal():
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

PROJECTS = {
    'F3_A_Minimal': (proj_a_minimal, 'T#20ms'),
    'F3_B_Orta': (proj_b_medium, 'T#20ms'),
    'F3_C_Stres': (proj_c_stress, 'T#20ms'),
}''' + s[j:]

rep("""    pins += [{'pin': p, 'pinType': 'digitalOutput', 'address': f'%QX0.{i}', 'alias': ''} for i, (p, _) in enumerate(DOUT)]""",
    """    pins += [{'pin': p, 'pinType': 'digitalOutput', 'address': f'%QX0.{i}', 'alias': ''} for i, (p, _) in enumerate(DOUT)]
    pins += [{'pin': p, 'pinType': 'analogInput', 'address': f'%IW{i}', 'alias': ''} for i, (p, _) in enumerate(STATS)]""")
rep("""    hdr += [f'    {v} : BOOL AT %QX0.{i};' for i, (_, v) in enumerate(DOUT)]""",
    """    hdr += [f'    {v} : BOOL AT %QX0.{i};' for i, (_, v) in enumerate(DOUT)]
    hdr += [f'    {v} : UINT AT %IW{i};' for i, (_, v) in enumerate(STATS)]""")
s = s.replace('Faz 2 Ladder test projelerini uretir', 'Faz 3 zamanlama test projelerini uretir (gen_ld_faz3)', 1)
open(sys.argv[2], 'w', encoding='utf-8', newline='\n').write(s)
print('ok')

# Proje ayarlarinda kart = Timing cihazi (FAZ 2 iskeleti F407 normal kartini gosteriyor).
s = open(sys.argv[2], encoding='utf-8').read()
a = "    json.dump(pj, open(os.path.join(d, 'project.json'), 'w', encoding='utf-8'), indent=2)\n"
assert a in s
s = s.replace(a, a + """    cfg_p = os.path.join(d, 'devices', 'configuration.json')
    cfg = json.load(open(cfg_p, encoding='utf-8'))
    cfg['deviceBoard'] = BOARD
    cfg.setdefault('vendorScreenDataByBoard', {})[BOARD] = {}
    json.dump(cfg, open(cfg_p, 'w', encoding='utf-8'), indent=2)
""", 1)
open(sys.argv[2], 'w', encoding='utf-8', newline='\n').write(s)

# Guvenli durum projesi: 5. cikis (PD11) ve proje basina DOUT listesi.
s = open(sys.argv[2], encoding='utf-8').read()
for a, b in [
    ("    pins += [{'pin': p, 'pinType': 'digitalOutput', 'address': f'%QX0.{i}', 'alias': ''} for i, (p, _) in enumerate(DOUT)]",
     "    dout = extra.get('dout', DOUT)\n"
     "    pins += [{'pin': p, 'pinType': 'digitalOutput', 'address': f'%QX0.{i}', 'alias': ''} for i, (p, _) in enumerate(dout)]"),
    ("    hdr += [f'    {v} : BOOL AT %QX0.{i};' for i, (_, v) in enumerate(DOUT)]",
     "    hdr += [f'    {v} : BOOL AT %QX0.{i};' for i, (_, v) in enumerate(dout)]"),
    ("PROJECTS = {",
     '''def proj_safe_state():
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
    'F3_S_GuvenliDurum': (proj_safe_state, 'T#20ms'),'''),
]:
    assert a in s, a[:60]
    s = s.replace(a, b, 1)
open(sys.argv[2], 'w', encoding='utf-8', newline='\n').write(s)

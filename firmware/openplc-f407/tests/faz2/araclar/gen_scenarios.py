"""Faz 2 davranis senaryolari: IEC 61131-3 tanimlarindan beklenen ciktilar.

Girisler: 0=a 1=b 2=c 3=d   Ciktilar: 0..3 = q0..q3 (PD12..PD15)
Zaman: k'inci taramada IEC zamani (k-1)*tick; WAIT n = ceil(n/tick) tarama.
"""
import os, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

class S:
    def __init__(self):
        self.l = []
    def t(self, name): self.l.append(f'# {name}'); return self
    def i(self, **kw):
        for k, v in kw.items(): self.l.append(f'IN {"abcd".index(k)} {int(v)}')
        return self
    def scan(self, n=1): self.l.append(f'SCAN {n}'); return self
    def wait(self, ms): self.l.append(f'WAIT {ms}'); return self
    def e(self, **kw):
        for k, v in kw.items(): self.l.append(f'EXPECT {int(k[1])} {int(v)}')
        return self
    def text(self): return '\n'.join(self.l) + '\n'

def logic():
    s = S()
    for m in range(16):
        a, b, c, d = (m >> 0) & 1, (m >> 1) & 1, (m >> 2) & 1, (m >> 3) & 1
        s.t(f'dogruluk tablosu a={a} b={b} c={c} d={d}').i(a=a, b=b, c=c, d=d).scan()
        s.e(q0=a and b, q1=a or b, q2=not a, q3=((a and not b) or c) and not d)
    return s

def setreset():
    s = S()
    s.t('baslangic').scan().e(q0=0, q1=0, q2=0, q3=0)
    s.t('SET bobini a ile kurulur').i(a=1).scan().e(q0=1)
    s.t('SET kalici (a birakildi)').i(a=0).scan(3).e(q0=1)
    s.t('RESET bobini b ile siler').i(b=1).scan().e(q0=0)
    s.i(b=0).scan().e(q0=0)
    s.t('SET ve RESET ayni anda: sonraki rung (RESET) baskin').i(a=1, b=1).scan().e(q0=0)
    s.i(a=0, b=0).scan()
    s.t('muhurleme: START (c) ile calisir').i(c=1).scan().e(q1=1)
    s.t('muhurleme: START birakilinca kendini tutar').i(c=0).scan(5).e(q1=1)
    s.t('muhurleme: STOP (d) ile durur').i(d=1).scan().e(q1=0)
    s.t('muhurleme: STOP birakilinca kapali kalir').i(d=0).scan(3).e(q1=0)
    s.t('muhurleme: START ve STOP birlikte -> STOP baskin').i(c=1, d=1).scan().e(q1=0)
    s.i(c=0, d=0).scan()
    s.t('iki giris AND (a ve c) -> q2').i(a=1).scan().e(q2=0).i(c=1).scan().e(q2=1).i(a=0).scan().e(q2=0)
    s.t('q3 hic kullanilmiyor').e(q3=0)
    return s

def edges():
    s = S()
    s.t('baslangic: F_TRIG/N kontagi sahte darbe uretmez').scan().e(q0=0, q1=0, q2=0, q3=0)
    s.t('P kontagi: a yukselen kenar -> SET q0').i(a=1).scan().e(q0=1, q1=0)
    s.t('a basili kalinca tekrar tetiklenmez').scan(5).e(q0=1, q1=0)
    s.t('N kontagi: a dusen kenar -> SET q1').i(a=0).scan().e(q1=1)
    s.t('d ile iki bobin de resetlenir').i(d=1).scan().e(q0=0, q1=0)
    s.i(d=0).scan()
    s.t('ayni taramada kenar + reset: reset rungu sonra -> baskin').i(a=1, d=1).scan().e(q0=0)
    s.i(a=0, d=0).scan().i(d=1).scan().i(d=0).scan().e(q0=0, q1=0)
    s.t('R_TRIG blogu: b yukselince tek tarama darbe').i(b=1).scan().e(q2=1, q3=0)
    s.t('R_TRIG darbesi bir sonraki taramada biter').scan().e(q2=0)
    s.t('F_TRIG blogu: b dusunce tek tarama darbe').i(b=0).scan().e(q3=1, q2=0)
    s.t('F_TRIG darbesi bir sonraki taramada biter').scan().e(q3=0)
    s.t('hizli darbe: tarama arasinda acilip kapanan giris gorulmez').i(b=1).i(b=0).scan().e(q2=0, q3=0)
    return s

def timers(tick):
    s = S()
    pre = (1000 // tick - 1) * tick           # PT'den bir tarama once
    s.t('baslangic').scan().e(q0=0, q1=0, q2=0, q3=0)
    # TON
    s.t('TON: IN yukselir, Q hemen 0').i(a=1).scan().e(q0=0)
    s.t('TON: PT dolmadan bir tarama once Q=0').wait(pre).e(q0=0)
    s.t('TON: tam PT=1s sonra Q=1').scan().e(q0=1)
    s.t('TON: IN dusunce Q hemen 0').i(a=0).scan().e(q0=0)
    s.t('TON reset: IN 500ms sonra birakilinca Q gelmez').i(a=1).scan().wait(500).i(a=0).scan().e(q0=0)
    s.t('TON reset: yeniden basinca sure bastan sayilir').i(a=1).scan().wait(pre).e(q0=0).scan().e(q0=1)
    s.i(a=0).scan()
    # TOF
    s.t('TOF: IN=1 iken Q=1').i(b=1).scan().e(q1=1)
    s.t('TOF: IN dustu, PT boyunca Q=1').i(b=0).scan().wait(pre).e(q1=1)
    s.t('TOF: PT sonunda Q=0').scan().e(q1=0)
    s.t('TOF art arda: gecikme sirasinda IN tekrar 1 -> sure yeniden baslar').i(b=1).scan().i(b=0).scan().wait(500)
    s.i(b=1).scan().e(q1=1).i(b=0).scan().wait(pre).e(q1=1).scan().e(q1=0)
    # TP
    s.t('TP: yukselen kenar 1s darbe baslatir').i(c=1).scan().e(q2=1)
    s.t('TP: IN erken birakilsa da darbe surer').i(c=0).scan().wait(300).e(q2=1)
    s.t('TP art arda: darbe sirasinda yeniden tetikleme sureyi uzatmaz').i(c=1).scan().i(c=0).scan()
    # baslangictan beri gecen: 1 + 1 + ceil(300/tick) + 1 + 1 tarama
    used = (2 + -(-300 // tick) + 2) * tick
    s.wait(1000 - used).e(q2=1).scan().e(q2=0)
    s.t('TP: sure dolduktan sonra yeni kenar yeni darbe').i(c=1).scan().e(q2=1).i(c=0).wait(1000).e(q2=0)
    # Tarama periyodu etkisi: PT=50ms
    if tick == 20:
        s.t('PT=50ms, tick=20ms: 40ms de Q=0').i(d=1).scan().scan(2).e(q3=0)
        s.t('PT=50ms, tick=20ms: ilk Q=1 60ms de (tarama katina yuvarlanir)').scan().e(q3=1)
    else:
        s.t('PT=50ms, tick=10ms: 40ms de Q=0').i(d=1).scan().scan(4).e(q3=0)
        s.t('PT=50ms, tick=10ms: Q=1 tam 50ms de').scan().e(q3=1)
    s.i(d=0).scan().e(q3=0)
    return s

def counters():
    s = S()
    def pulse(x, n=1):
        for _ in range(n):
            s.i(**{x: 1}).scan().i(**{x: 0}).scan()
    s.t('baslangic: CTD.Q ve CTUD.QD = (CV<=0) -> 1').scan().e(q0=0, q1=1, q2=0, q3=1)
    s.t('d: CTU reset, CTD yukle (CV=3), CTUD reset').i(d=1).scan().i(d=0).scan().e(q0=0, q1=0, q2=0, q3=1)
    s.t('a 1 darbe: CTU=1, CTUD=1')
    pulse('a'); s.e(q0=0, q2=0, q3=0)
    s.t('a 2. darbe: CTUD=2 -> QU')
    pulse('a'); s.e(q0=0, q2=1)
    s.t('a 3. darbe: CTU=3 -> Q')
    pulse('a'); s.e(q0=1, q2=1)
    s.t('a basili tutulunca tek sayilir (kenar algilama)').i(a=1).scan(20).i(a=0).scan().e(q0=1)
    s.t('d reset sonrasi CTU 0, CTD yeniden 3').i(d=1).scan().i(d=0).scan().e(q0=0, q1=0, q2=0, q3=1)
    s.t('a basili tutma: sadece 1 sayim (CTU=1, Q=0)').i(a=1).scan(20).i(a=0).scan().e(q0=0, q3=0)
    s.t('hizli darbe: taramadan kisa darbe kaybolur').i(a=1).i(a=0).scan().i(a=1).i(a=0).scan().e(q0=0)
    s.t('her taramada bir darbe (en hizli gorulebilen): 2 darbe daha -> CTU=3')
    pulse('a', 2); s.e(q0=1)
    s.t('CTD: b ile 3 darbe -> CV=0 -> Q')
    pulse('b', 2); s.e(q1=0)
    pulse('b'); s.e(q1=1)
    s.t('CTUD: a ve b ayni taramada -> degisim yok')
    s.i(d=1).scan().i(d=0).scan()          # CTUD=0
    pulse('a')                              # CTUD=1
    s.i(a=1, b=1).scan().i(a=0, b=0).scan().e(q2=0, q3=0)
    s.t('CTUD: b darbe -> 0 -> QD')
    pulse('b'); s.e(q3=1)
    s.t('CTUD: c (LD) -> CV=PV=2 -> QU').i(c=1).scan().i(c=0).scan().e(q2=1, q3=0)
    s.t('CTUD: R (d) LD den once gelir').i(c=1, d=1).scan().e(q2=0, q3=1)
    s.i(c=0, d=0).scan()
    return s

def onboard_timers():
    # Yalnizca a=PA0. PT=2s=100 tarama (20 ms). Mavi LED: 480 ms TON ciftiyle 1 Hz flasor.
    s = S()
    s.t('baslangic: tum LED sonuk').scan().e(q0=0, q1=0, q2=0, q3=0)          # tarama 0
    s.t('flasor: 460 ms de mavi sonuk').scan(23).e(q3=0)                      # tarama 23
    s.t('flasor: 480 ms de mavi yanar').scan().e(q3=1)
    s.t('flasor: 960 ms ye kadar yanik').scan(24).e(q3=1)
    s.t('flasor: 980 ms de soner (500 ms acik)').scan().e(q3=0)
    s.t('flasor: 1460 ms de hala sonuk').scan(24).e(q3=0)
    s.t('flasor: 1480 ms de yeniden yanar (periyot tam 1 s)').scan().e(q3=1)
    s.t('kisa basis: TOF ve TP hemen yanar, TON yanmaz').i(a=1).scan().e(q0=0, q1=1, q2=1)
    s.wait(480).i(a=0).scan().e(q0=0, q1=1, q2=1)
    s.t('kisa basis: TP 2 s de soner').scan(74).e(q2=1).scan().e(q2=0, q1=1)
    s.t('kisa basis: TOF birakistan 2 s sonra soner').scan(24).e(q1=1).scan().e(q1=0, q0=0)
    s.t('uzun basis: TON 2 s de yanar, TP ayni anda soner').i(a=1).scan().e(q1=1, q2=1)
    s.scan(99).e(q0=0, q2=1).scan().e(q0=1, q2=0)
    s.t('uzun basis: basili kaldikca yesil yanik').scan(100).e(q0=1, q1=1, q2=0)
    s.t('uzun basis: birakinca yesil hemen soner, turuncu 2 s daha').i(a=0).scan().e(q0=0, q1=1)
    s.scan(99).e(q1=1).scan().e(q1=0)
    s.t('art arda basis: TP uzamaz, TOF yeniden baslar').i(a=1).scan().scan(4).i(a=0).scan().scan(4)
    s.i(a=1).scan().e(q1=1, q2=1).scan(4).i(a=0).scan()
    s.scan(84).e(q2=1).scan().e(q2=0, q1=1)
    s.scan(14).e(q1=1).scan().e(q1=0, q0=0)
    return s

def fast_counters():
    # PV=10: tam 10. darbede LED yanmali, 9. da yanmamali.
    s = S()
    def pulse(x, n=1, hi=1, lo=1):
        for _ in range(n):
            s.i(**{x: 1}).scan(hi).i(**{x: 0}).scan(lo)
    s.t('baslangic: CTD.Q ve CTUD.QD = 1').scan().e(q0=0, q1=1, q2=0, q3=1)
    s.t('d: CTU=0, CTD=10, CTUD=0').i(d=1).scan().i(d=0).scan().e(q0=0, q1=0, q2=0, q3=1)
    s.t('USER 9 hizli darbe (1 tarama acik/1 kapali, 25 Hz): henuz 10 degil')
    pulse('a', 9); s.e(q0=0, q2=0, q3=0)
    s.t('10. darbe: CTU=10 ve CTUD=10 -> yesil ve kirmizi')
    pulse('a'); s.e(q0=1, q2=1)
    s.t('fazla darbe: PV de doyar, LED ler yanik kalir')
    pulse('a', 5, 3, 3); s.e(q0=1, q2=1)
    s.t('d reset: CTU=0, CTD=10, CTUD=0').i(d=1).scan().i(d=0).scan().e(q0=0, q1=0, q2=0, q3=1)
    s.t('taramadan kisa darbeler sayilmaz').i(a=1).i(a=0).scan().i(a=1).i(a=0).scan()
    pulse('a', 9); s.e(q0=0)
    pulse('a'); s.e(q0=1)
    s.t('PE7 9 darbe: CTD=1, turuncu sonuk')
    pulse('b', 9); s.e(q1=0)
    s.t('PE7 10. darbe: CTD=0 -> turuncu')
    pulse('b'); s.e(q1=1)
    return s

SC = {
    'F2_01_Mantik': logic(),
    'F2_02_SetReset_Muhurleme': setreset(),
    'F2_03_Kenar_RTRIG_FTRIG': edges(),
    'F2_04_Zamanlayicilar_20ms': timers(20),
    'F2_05_Zamanlayicilar_10ms': timers(10),
    'F2_06_Sayaclar': counters(),
    'F2_07_Kart_Zamanlayicilar': onboard_timers(),
    'F2_08_Hizli_Sayac_CV': fast_counters(),
}
for k, v in SC.items():
    open(os.path.join(OUT, k + '.txt'), 'w', newline='\n').write(v.text())
    print(k, sum(1 for x in v.l if x.startswith('EXPECT')), 'kontrol')

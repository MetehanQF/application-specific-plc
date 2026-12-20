TEST 'TON: ET artar, PT de Q, IN dusunce ET=0'
  VAR t : TON; END_VAR
  t(IN := TRUE, PT := T#100ms);
  ASSERT_FALSE(t.Q);
  ADVANCE_TIME(T#40ms);
  t(IN := TRUE, PT := T#100ms);
  ASSERT_EQ(t.ET, T#40ms);
  ADVANCE_TIME(T#60ms);
  t(IN := TRUE, PT := T#100ms);
  ASSERT_TRUE(t.Q);
  ASSERT_EQ(t.ET, T#100ms);
  t(IN := FALSE, PT := T#100ms);
  ASSERT_FALSE(t.Q);
  ASSERT_EQ(t.ET, T#0ms);
END_TEST

TEST 'TOF: IN dusunce Q PT boyunca 1, ET artar'
  VAR t : TOF; END_VAR
  t(IN := TRUE, PT := T#100ms);
  ASSERT_TRUE(t.Q);
  t(IN := FALSE, PT := T#100ms);
  ADVANCE_TIME(T#50ms);
  t(IN := FALSE, PT := T#100ms);
  ASSERT_TRUE(t.Q);
  ASSERT_EQ(t.ET, T#50ms);
  ADVANCE_TIME(T#50ms);
  t(IN := FALSE, PT := T#100ms);
  ASSERT_FALSE(t.Q);
END_TEST

TEST 'TP: darbe PT kadar, yeniden tetikleme uzatmaz'
  VAR t : TP; END_VAR
  t(IN := TRUE, PT := T#100ms);
  ASSERT_TRUE(t.Q);
  ADVANCE_TIME(T#60ms);
  t(IN := FALSE, PT := T#100ms);
  t(IN := TRUE, PT := T#100ms);
  ASSERT_TRUE(t.Q);
  ADVANCE_TIME(T#40ms);
  t(IN := TRUE, PT := T#100ms);
  ASSERT_FALSE(t.Q);
END_TEST

TEST 'CTU: CV PV de doyar, R sifirlar'
  VAR c : CTU; i : INT; END_VAR
  FOR i := 1 TO 5 DO
    c(CU := TRUE, R := FALSE, PV := 3);
    c(CU := FALSE, R := FALSE, PV := 3);
  END_FOR;
  ASSERT_EQ(c.CV, 3);
  ASSERT_TRUE(c.Q);
  c(CU := FALSE, R := TRUE, PV := 3);
  ASSERT_EQ(c.CV, 0);
  ASSERT_FALSE(c.Q);
END_TEST

TEST 'CTD: LD ile PV yuklenir, 0 da durur'
  VAR c : CTD; i : INT; END_VAR
  c(CD := FALSE, LD := FALSE, PV := 2);
  ASSERT_EQ(c.CV, 0);
  ASSERT_TRUE(c.Q);
  c(CD := FALSE, LD := TRUE, PV := 2);
  ASSERT_EQ(c.CV, 2);
  FOR i := 1 TO 4 DO
    c(CD := TRUE, LD := FALSE, PV := 2);
    c(CD := FALSE, LD := FALSE, PV := 2);
  END_FOR;
  ASSERT_EQ(c.CV, 0);
  ASSERT_TRUE(c.Q);
END_TEST

TEST 'CTUD: yukari/asagi, es zamanli kenar degistirmez, R > LD'
  VAR c : CTUD; END_VAR
  c(CU := TRUE, CD := FALSE, R := FALSE, LD := FALSE, PV := 5);
  c(CU := FALSE, CD := FALSE, R := FALSE, LD := FALSE, PV := 5);
  ASSERT_EQ(c.CV, 1);
  c(CU := TRUE, CD := TRUE, R := FALSE, LD := FALSE, PV := 5);
  ASSERT_EQ(c.CV, 1);
  c(CU := FALSE, CD := FALSE, R := FALSE, LD := TRUE, PV := 5);
  ASSERT_EQ(c.CV, 5);
  ASSERT_TRUE(c.QU);
  c(CU := FALSE, CD := FALSE, R := TRUE, LD := TRUE, PV := 5);
  ASSERT_EQ(c.CV, 0);
  ASSERT_TRUE(c.QD);
END_TEST

TEST 'R_TRIG / F_TRIG: tek cagri darbe, baslangicta sahte darbe yok'
  VAR r : R_TRIG; f : F_TRIG; END_VAR
  f(CLK := FALSE);
  ASSERT_FALSE(f.Q);
  r(CLK := TRUE);
  ASSERT_TRUE(r.Q);
  r(CLK := TRUE);
  ASSERT_FALSE(r.Q);
  f(CLK := TRUE);
  f(CLK := FALSE);
  ASSERT_TRUE(f.Q);
  f(CLK := FALSE);
  ASSERT_FALSE(f.Q);
END_TEST

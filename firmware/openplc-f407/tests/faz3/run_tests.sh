#!/usr/bin/env bash
# FAZ 3 otomatik testleri: A/B/C host davranisi, acilis (safe-state) senaryolari, zamanlayici benzetimi.
# Once: derle_hepsi.ps1 (FAZ 3) ve FAZ2_Testler/derle_hepsi.ps1 ile CLI derlemesi yapilmis olmali.
HERE=$(cd "$(dirname "$0")" && pwd)
F2="$HERE/../FAZ2_Testler"
H="$F2/harness/harness.cpp"
W=${TMPDIR:-/tmp}/f407-faz3-tests
FAIL=0

build() { # proje_klasoru board_adi cikis_dizini
  local src="$1/build/$2/src" w="$3"
  [ -f "$src/defines.h" ] || { echo "ONCE DERLEYIN: $src"; return 1; }
  rm -rf "$w"; mkdir -p "$w"; cp -r "$src" "$w/src"
  ( cd "$w" && for f in arduino_runtime_glue configuration pou_MAIN generated_debug; do
      g++ -std=gnu++14 -O1 -c -I src "src/$f.cpp" -o "$f.o" || exit 1; done
    g++ -std=gnu++14 -I src "$H" *.o -o test.exe ) > "$w.log" 2>&1
}
run() { # exe senaryo etiket
  out=$("$1" < "$2"); rc=$?
  echo "$3: $(echo "$out" | tail -1) $( [ $rc -eq 0 ] && echo GECTI || echo KALDI )"
  echo "$out" | grep '^FAIL' | head -5
  [ $rc -eq 0 ] || FAIL=1
}

echo "== A/B/C zamanlama projeleri (host davranisi)"
for p in F3_A_Minimal F3_B_Orta F3_C_Stres F3_S_GuvenliDurum; do
  build "$HERE/projeler/$p" "STM32F407 Discovery Timing (SWD)" "$W/$p" || { FAIL=1; continue; }
  run "$W/$p/test.exe" "$HERE/senaryolar/$p.txt" "$p"
done
run "$W/F3_S_GuvenliDurum/test.exe" "$HERE/senaryolar/F3_S_GuvenliDurum_buton_basili.txt" "F3_S_buton_basili"

echo "== Acilis / safe-state senaryolari"
for t in F2_07_normal:F2_07_Kart_Zamanlayicilar F2_07_buton_basili:F2_07_Kart_Zamanlayicilar \
         F2_06_normal:F2_06_Sayaclar F2_06_buton_basili:F2_06_Sayaclar F2_03_buton_basili:F2_03_Kenar_RTRIG_FTRIG; do
  s=${t%%:*}; p=${t##*:}
  [ -x "$W/$p/test.exe" ] || build "$F2/projeler/$p" "STM32F407 Discovery (SWD)" "$W/$p" || { FAIL=1; continue; }
  run "$W/$p/test.exe" "$HERE/senaryolar/F3_SS_$s.txt" "$s"
done

echo "== Tarama zamanlayicisi benzetimi"
bash "$HERE/sim/run_sim.sh" "$F2/projeler/F2_07_Kart_Zamanlayicilar" | grep '^\[' || true
bash "$HERE/sim/run_sim.sh" "$F2/projeler/F2_07_Kart_Zamanlayicilar" > /dev/null || FAIL=1
exit $FAIL

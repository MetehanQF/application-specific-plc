#!/usr/bin/env bash
# Builds scan_sim against a CLI-compiled project (default F2_07) and checks each scenario.
# PASS/FAIL here is about the scheduler logic; the costs (exec, debug bytes) are assumptions, not measurements.
HERE=$(cd "$(dirname "$0")" && pwd)
PROJ=${1:-"$HERE/../../FAZ2_Testler/projeler/F2_07_Kart_Zamanlayicilar"}
SRC="$PROJ/build/STM32F407 Discovery (SWD)/src"
[ -f "$SRC/defines.h" ] || { echo "Once projeyi CLI ile derleyin: $SRC/defines.h yok"; exit 2; }
W=${TMPDIR:-/tmp}/f407-faz3-sim
rm -rf "$W"; mkdir -p "$W"; cp -r "$SRC" "$W/src"
( cd "$W" && for f in arduino_runtime_glue configuration pou_MAIN generated_debug; do
    g++ -std=gnu++14 -O1 -c -I src "src/$f.cpp" -o "$f.o" || exit 1; done
  g++ -std=gnu++14 -O1 -I src "$HERE/scan_sim.cpp" *.o -o sim.exe ) || { echo "derleme hatasi"; exit 2; }

FAIL=0
check() { # scenario, grep pattern, description
  out=$("$W/sim.exe" "$1")
  if echo "$out" | grep -q "$2"; then r=GECTI; else r=KALDI; FAIL=1; fi
  echo "[$r] $1: $3"
  echo "$out" | sed 's/^/      /'
}
check nominal     'max=20050 avg=20000 late=0' 'araliklar 20 ms, gec tarama yok'
check nominal     'rise at 3000 ms'            'TON 2 s tam 3000 ms de'
check wrap        'max=20050 avg=20000 late=0' 'micros() 32 bit tasmasinda araliklar bozulmuyor'
check wrap        'rise at 3000 ms'            'micros() tasmasinda TON dogru'
check transient   'rise at 3000 ms'            'tek 100 ms asimdan sonra zamanlayicilar telafi ediyor'
check transient   'max_back_to_back=4'         'asim sonrasi 4 tarama art arda kosuyor (telafi)'
check debug_large 'avg=20000'                  'debug yaniti ortalamayi bozmuyor'
check debug_large 'rise at 3000 ms'            'debug yaniti zamanlayicilari bozmuyor'
check sustained   'rise at 3540 ms'            'BULGU: surekli asimda TON gercek zamanda %25 uzuyor (beklenen bulgu)'
exit $FAIL

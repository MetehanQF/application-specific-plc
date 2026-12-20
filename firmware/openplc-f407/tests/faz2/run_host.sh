#!/usr/bin/env bash
# Her test projesinin firmware'e giren C++ kaynaklarini host'ta derleyip senaryoyu kosar.
P2=$(cd "$(dirname "$0")" && pwd)
WORK=${TMPDIR:-/tmp}/f407-faz2-host
TOTAL=0
for proj in "$P2"/projeler/*/; do
  name=$(basename "$proj")
  src="$proj/build/STM32F407 Discovery (SWD)/src"
  # Editor Build & Upload removes defines.h from build/; the CLI compile (derle_hepsi.ps1) keeps it.
  if [ ! -f "$src/defines.h" ]; then echo "$name: ONCE DERLEYIN (derle_hepsi.ps1) - build/ icinde defines.h yok"; TOTAL=1; continue; fi
  w="$WORK/$name"
  rm -rf "$w"; mkdir -p "$w"
  cp -r "$src" "$w/src"
  ( cd "$w" && for f in arduino_runtime_glue configuration pou_MAIN generated_debug; do
      g++ -std=gnu++14 -O1 -c -I src "src/$f.cpp" -o "$f.o" || exit 1
    done && g++ -std=gnu++14 -I src "$P2/harness/harness.cpp" *.o -o test.exe ) > "$w/build.log" 2>&1 \
    || { echo "$name: HOST DERLEME HATASI"; tail -5 "$w/build.log"; TOTAL=1; continue; }
  out=$("$w/test.exe" < "$P2/senaryolar/$name.txt"); rc=$?
  echo "$name: $(echo "$out" | tail -1) $( [ $rc -eq 0 ] && echo GECTI || echo KALDI )"
  echo "$out" | grep '^FAIL' | head -10
  [ $rc -ne 0 ] && TOTAL=1
done
exit $TOTAL

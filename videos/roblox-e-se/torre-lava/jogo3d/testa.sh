# uso: testa.sh cena t1 t2 t3 → folha de inspeção
cd "$(dirname "$0")"; export CHROME_PATH="$(cygpath -w "$(find ~/.cache/hyperframes/chrome -name chrome-headless-shell.exe | head -1)")"
c=$1; shift; node render.mjs at "$@" --q=rascunho --w=640 --p=cena=$c 2>&1 | tail -4; mkdir -p teste; cat /dev/null; ls out/teste | head; i=0; for f in out/teste/*; do cp "$f" teste/$c-$i.jpg; i=$((i+1)); done

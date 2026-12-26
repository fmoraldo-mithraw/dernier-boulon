#!/bin/bash
# Joue plusieurs parties a la fois : test/ensemble.sh [-j 4] villages quartiers ...   (apres test/bench.sh)
# Chacune a son /tmp, son ecran et sa copie du banc (overlay) ; resultat dans test/parties/<nom>.out, captures dans test/vues/<nom>/.
cd "$(dirname "$0")/.."; R=$PWD
if [ "$1" = "--une" ]; then   # dans l'espace isole
 p=$2; n=$3; V=$R/test/vues/$p; mkdir -p "$V";
 mount -t tmpfs tmpfs /tmp && mkdir -p /tmp/haut /tmp/travail /tmp/.X11-unix && chmod 1777 /tmp /tmp/.X11-unix || exit 9
 [ -n "$XKB" ] && ln -sfn "$XKB" /tmp/xkb
 mount -t overlay overlay -o "lowerdir=$R/test/bench,upperdir=/tmp/haut,workdir=/tmp/travail,userxattr" "$R/test/bench" || exit 8
 "${XVFB:-Xvfb}" ":$n" -screen 0 1280x800x24 -listen tcp >/dev/null 2>&1 & sleep 2
 F2DISPLAY=":$n" DISPLAY=":$n" timeout 900 python3 -u "test/parties/$p.py" > "test/parties/$p.out" 2>&1 < /dev/null; c=$?
 cp test/bench/*.jpg "$V"/ 2>/dev/null; echo "== $p : code $c, OK $(grep -a -c '^   OK' "test/parties/$p.out"), !!! $(grep -a -c '!!!' "test/parties/$p.out")"; exit 0
fi
J=4; [ "$1" = "-j" ] && { J=$2; shift 2; }
i=20; for p in "$@"; do i=$((i+1)); echo "$p $i"; done | xargs -P "$J" -L 1 bash -c 'unshare -rmpf --mount-proc bash test/ensemble.sh --une "$0" "$1"'
echo FINI

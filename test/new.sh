#!/bin/bash
# Lance une nouvelle partie dans le moteur de test (ecran virtuel :7, ou F2DISPLAY).
cd "$(dirname "$0")/bench"; for q in $(pgrep -x fallout2-ce); do [ "$(readlink /proc/$q/cwd)" = "$PWD" ] && kill -9 $q; done; sleep 0.5; export DISPLAY="${F2DISPLAY:-:7}" SDL_AUDIODRIVER=dummy; rm -f /tmp/f2cmd
(setsid nohup ${F2GDB:+gdb -batch -ex run -ex "bt 40" --args} ./fallout2-ce > ce.log 2>&1 < /dev/null; echo "exit $?" >> ce.log) > /dev/null 2>&1 &
sleep 9; xdotool key n; sleep 3; xdotool key t; sleep 6; xdotool key Escape; sleep 5

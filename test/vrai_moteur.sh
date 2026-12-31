#!/bin/bash
# La rencontre du Docteur dans le VRAI moteur (fallout2.exe et sfall, sous Wine, copie du jeu dans ~/boulon-banc/linux_vrai), que le banc ne sait pas jouer. Deux minutes ; captures dans $1/a0.png a a8.png.
#   bash test/vrai_moteur.sh DOSSIER [jours]      jours depuis la premiere visite de Church-City : 7, on le rencontre ; 6, jamais (le karma ne compte plus)
# Un petit script global (gl_essai) charge la partie, regle le jour de la visite, ouvre la carte du monde et retente le tirage a chaque instant.
O=$(realpath -m "$1"); K=${2:-7}; B=$HOME/boulon-banc; J="$B/linux_vrai/home/.local/share/Steam/steamapps/common/Fallout 2"; mkdir -p "$O"; W=$(mktemp -d); cd $W; cp $B/sfsrc/sfall/artifacts/scripting/headers/*.h .
cat > gl_essai.ssl <<S
#include "sfall.h"
procedure start;
variable t := 0;
procedure start begin
   if (game_loaded) then begin
      set_global_script_type(3);
      set_global_script_repeat(6);
      t := 0;
   end
   t := t + 1;
   if (in_world_map) then begin
      set_sfall_global("bodocjet", 0);
      return;
   end
   if (t == 6) then begin
      set_global_var(0, -100);
      set_sfall_global("boegljou", (game_time / 864000) + 1 - $K);
      set_sfall_global("bodocque", 0);
      world_map;
   end
end
S
$B/soif/deps/sslc/build/bin/sslc -q -O2 gl_essai.ssl -o gl_essai.int
rsync -a --delete $B/soif/work/game/mods/dernier_boulon/ "$J/mods/dernier_boulon/"; cp gl_essai.int "$J/mods/dernier_boulon/scripts/"
cat > jeu2.sh <<'H'
. $HOME/boulon-banc/wine.sh; sleep 2; cap(){ DISPLAY=:58 import -window root $O/$1.png; }
cat > $R/tmp/jeu.sh <<'I'
cd "/jeu/.local/share/Steam/steamapps/common/Fallout 2" && exec /usr/lib/wine/wine fallout2.exe
I
export LIBGL_ALWAYS_SOFTWARE=1; dans /bin/bash /tmp/jeu.sh > /tmp/jeu.log 2>&1 & X=$B/root/usr/bin/xdotool; k(){ DISPLAY=:58 $X key $1; }; c(){ DISPLAY=:58 $X mousemove $1 $2; sleep .3; DISPLAY=:58 $X mousedown 1; sleep .2; DISPLAY=:58 $X mouseup 1; }
sleep 20; k l; sleep 3; k Return; sleep 42; cap a0; c 560 420; sleep 3; cap a1; sleep 2; cap a2; sleep 2; cap a3; sleep 3; cap a4; c 600 300; sleep 4; cap a5; sleep 5; cap a6; sleep 6; cap a7; sleep 6; cap a8
H
export O LD_LIBRARY_PATH=$B/root/usr/lib/x86_64-linux-gnu; timeout 150 unshare -rmnpf --mount-proc bash $W/jeu2.sh > /dev/null 2>&1; rm -f "$J/mods/dernier_boulon/scripts/gl_essai.int"; ls $O

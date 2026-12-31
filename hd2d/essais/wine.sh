# Le rendu HD-2D sous un vrai Wine, dans l'espace isole de linux_vrai (voir CLAUDE.md, installateur Linux) ; remet tout comme avant.
#   wsl -e bash -c 'PHOTOS=60000 MAXI=150 unshare -rmnpf --mount-proc bash /mnt/e/gitroot/dernier-boulon/hd2d/essais/wine.sh' : l'image arrive dans E:\hd2d-essai\vues\vue_0.bmp. Le processeur calcule tout : compter deux minutes.
. $HOME/boulon-banc/env.sh >/dev/null 2>&1
eval "$(sed 's/1024x768x24/1600x900x24/; s/WINEARCH=win32/WINEARCH=win32 WINEDLLOVERRIDES=ddraw=n,b/' $HOME/boulon-banc/wine.sh)"; sleep 3; unset LD_LIBRARY_PATH; ls /tmp/.X11-unix
J="$D/home/.local/share/Steam/steamapps/common/Fallout 2"; W=/mnt/e/hd2d-essai
S=$B/linux_vrai/hd_garde; mkdir -p $S; cp "$J/ddraw.dll" "$J/ddraw.ini" "$J/f2_res.ini" $S/
cp $W/sortie/ddraw.dll "$J/ddraw.dll"
sed -i 's/^Mode=[0-9]*/Mode=5/; s/^GraphicsWidth=[0-9]*/GraphicsWidth=1280/; s/^GraphicsHeight=[0-9]*/GraphicsHeight=720/; s/^SkipOpeningMovies=[0-9]*/SkipOpeningMovies=2/' "$J/ddraw.ini"
sed -i 's/^GRAPHICS_MODE=[0-9]*/GRAPHICS_MODE=0/; s/^SCALE_2X=[0-9]*/SCALE_2X=0/; s/^SCR_WIDTH=[0-9]*/SCR_WIDTH=1280/; s/^SCR_HEIGHT=[0-9]*/SCR_HEIGHT=720/' "$J/f2_res.ini"
[ -d "$J/data/SAVEGAME/SLOT42" ] || { mkdir -p "$J/data/SAVEGAME"; cp -r "$W/essai_jeu/data/SAVEGAME/SLOT42" "$J/data/SAVEGAME/"; }
printf '[HD2D]\r\nActif=1\r\nFlou=2\r\nFin=1\r\nLumiere=-1\r\n[Essai]\r\nPartie=42\r\nPhotos=%s\r\nDossier=.\\vue_\r\n' "${PHOTOS:-3000}" > "$J/hd2d.ini"
rm -f "$J/sfall-log.txt" "$J/message.txt" "$J"/vue_* "$J/plantage.txt"
cat > $R/tmp/jeu.sh <<'H'
cd "/jeu/.local/share/Steam/steamapps/common/Fallout 2" && exec /usr/lib/wine/wine fallout2.exe
H
grep -nE "^(Mode|GraphicsW|GRAPHICS_M|SCR_W)" "$J/ddraw.ini" "$J/f2_res.ini" | sed "s/.*Fallout 2.//"; md5sum "$J/ddraw.dll" $W/sortie/ddraw.dll | cut -c1-34; t0=$(date +%s); WD=err+all,fixme-all timeout ${MAXI:-100} bash -c "$(declare -f dans); R=$R P=$P WD=err+all,+loaddll dans /bin/bash /tmp/jeu.sh" > /tmp/jeu.log 2>&1; echo "code $? en $(( $(date +%s)-t0 )) s"
cat "$J/message.txt" 2>/dev/null; grep -iE "ddraw|d3d|f2_res" /tmp/jeu.log | cut -c1-140 | head -12; tail -c 600 "$J/sfall-log.txt"; echo; grep -iE "err:" /tmp/jeu.log | sort | uniq -c | sort -rn | head -8 | cut -c1-180; grep -a "HD2D" "$J/sfall-log.txt" | cut -c1-170 | tail -8; [ -f "$J/plantage.txt" ] && head -8 "$J/plantage.txt"
mkdir -p $W/vues; cp "$J"/vue_*.bmp $W/vues/ 2>/dev/null; ls "$J"/vue_* 2>/dev/null
cp $S/ddraw.dll $S/ddraw.ini $S/f2_res.ini "$J/"; rm -f "$J/hd2d.ini" "$J"/vue_*

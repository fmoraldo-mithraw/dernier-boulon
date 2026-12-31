# faux dossier de jeu : fichiers vides, vrai rpu.dat, vrais fichiers de sfall
F=/e/hd2d-essai/faux; rm -rf $F; mkdir -p $F/mods; cd $F; : > master.dat; : > critter.dat; : > fallout2.exe
ln /e/hd2d-essai/essai_jeu/mods/rpu.dat mods/rpu.dat 2>/dev/null || cp /e/hd2d-essai/essai_jeu/mods/rpu.dat mods/; printf 'rpu.dat\r\n' > mods/mods_order.txt; cp /e/hd2d-essai/essai_jeu/d3dx9_43.dll .; cp /e/hd2d-essai/origine/{ddraw.dll,ddraw.ini,f2_res.ini} .

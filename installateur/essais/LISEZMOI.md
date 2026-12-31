# Essayer les installateurs sans toucher au vrai jeu
- `paquet_essai.py` : ajoute le dossier `hd2d` au dernier `mod.zip` préparé (copié dans `E:\hd2d-essai\inst`), pour ne pas refabriquer tout le mod.
- `faux.sh` : un faux dossier de jeu (`E:\hd2d-essai\faux`), avec les vrais fichiers de sfall. Puis l'exe avec `/silencieux "/dossier=..." [/hd2d | /sans-hd2d | /enlever]`.
- `fenetre.ps1` : la fenêtre de l'installateur Windows en images, dans les langues demandées, sans l'afficher.
- `linux_inst.sh`, puis `linux_menu.sh` (dans WSL) : le paquet `.run`, joué sans fenêtre puis par son menu.
- `essai_pose.py` : la logique de `hd2d/installe.py`, cas par cas.

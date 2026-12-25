#!/bin/bash
# Joue une partie : test/run.sh test/parties/villages.py   (resultat a cote, en .out)
pgrep -f "Xvfb :7" >/dev/null || { setsid nohup Xvfb :7 -screen 0 1280x800x24 >/dev/null 2>&1 & sleep 1; }
timeout ${2:-1200} python3 -u "$1" > "${1%.py}.out" 2>&1; grep '!!!' "${1%.py}.out" || echo "aucune erreur"

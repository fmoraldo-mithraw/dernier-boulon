T=~/hd_essai_linux; cd $T/jeu; r() { printf "$1" | timeout 40 python3 $T/essai.run --terminal --lang=$2 --folder=$T/jeu 2>&1 | grep -vE "^ *[0-9]+ %|^$" | cut -c1-150; }
echo "=== installer, puis menu"; r '1\nn\n7\n' en | tail -12; echo "=== ajouter le HD-2D"; r '2\ny\n8\n' pl | tail -14; grep -m1 "^Mode" ddraw.ini
echo "=== l'enlever"; r '2\n8\n' fr | tail -12; grep -m1 "^Mode" ddraw.ini

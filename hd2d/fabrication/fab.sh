# fab.sh : compile, et echoue si la compilation echoue
cd /e/hd2d-essai; rm -f sortie/ddraw.dll; timeout 100 bash compat/compile.sh > compat/compile.log 2>&1; grep -E "error|erreur" compat/compile.log | sort -u | cut -c1-240 | head -20; [ -f sortie/ddraw.dll ] && echo "compile"

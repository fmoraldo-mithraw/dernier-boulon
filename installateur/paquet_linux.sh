#!/bin/bash
# L'installateur Linux, en un seul fichier : un petit script sh qui cherche Python 3, puis un zip que Python lance (installateur_linux.py, les textes, le mod).
#   ./installateur/paquet_linux.sh Dernier-Boulon-alpha-3-linux.run      (apres ./installateur/paquet.sh, qui prepare work/installateur/mod.zip)
set -e; cd "$(dirname "$0")/.."; O=work/installateur; S="${1:?fichier a ecrire}"; [ -f $O/mod.zip ] || { echo "Lancer d'abord ./installateur/paquet.sh"; exit 1; }
python3 - "$O" "$S" <<'P'
import sys,os,zipfile
o,s=sys.argv[1:]; tete=b'''#!/bin/sh
# Dernier Boulon / Last Bolt : installateur pour Linux. chmod +x, puis double clic, ou ./ce-fichier --help
command -v python3 >/dev/null 2>&1 || { m="Python 3 est necessaire. / Python 3 is needed (package: python3)."; echo "$m" >&2; command -v zenity >/dev/null && zenity --error --text="$m"; exit 1; }
exec python3 "$0" "$@"
exit 1
'''
with open(s,'wb') as f:
    f.write(tete)
    with zipfile.ZipFile(f,'w',zipfile.ZIP_DEFLATED) as z:
        z.write('installateur/installateur_linux.py','__main__.py'); z.write('installateur/langues.txt','langues.txt'); z.write('hd2d/installe.py','hd2d.py')
        for n in ('elevators.ini','cityreps.txt'): z.write(o+'/'+n,n)
        z.write(o+'/mod.zip','mod.zip',zipfile.ZIP_STORED)
os.chmod(s,0o755); print(s,os.path.getsize(s))
P

# Seconde moitie de l'installateur, dans Windows : compile l'exe avec le compilateur livre avec Windows (rien a installer).
#   powershell -ExecutionPolicy Bypass -File compile.ps1 -Paquet <dossier de paquet.sh> -Sortie <fichier.exe>
param([Parameter(Mandatory=$true)][string]$Paquet,[Parameter(Mandatory=$true)][string]$Sortie)
$ici=Split-Path -Parent $MyInvocation.MyCommand.Path; $csc="$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
& $csc /nologo /target:winexe /platform:anycpu /optimize+ /codepage:65001 "/out:$Sortie" "/win32icon:$Paquet\boulon.ico" "/win32manifest:$ici\app.manifest" "/resource:$Paquet\mod.zip,mod.zip" "/resource:$Paquet\elevators.ini,elevators.ini" "/resource:$Paquet\cityreps.txt,cityreps.txt" "/resource:$ici\langues.txt,langues.txt" /r:System.dll /r:System.Core.dll /r:System.Drawing.dll /r:System.Windows.Forms.dll /r:System.IO.Compression.dll "$ici\Installateur.cs"
exit $LASTEXITCODE

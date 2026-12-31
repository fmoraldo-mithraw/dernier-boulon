# lance la copie du jeu sans fenetre visible (voir Discreet dans HD2D.cpp) ; s'arrete des qu'elle se ferme, plante, ou apres $max secondes
param([int]$max=25)
$t0=Get-Date; $p=Start-Process E:\hd2d-essai\essai_jeu\fallout2.exe -WorkingDirectory E:\hd2d-essai\essai_jeu -PassThru; $etat='trop long'
$null=$p.Handle
while(((Get-Date)-$t0).TotalSeconds -lt $max){ Start-Sleep -Milliseconds 300; if(-not $p -or $p.HasExited){ $etat="ferme seul, code $($p.ExitCode)"; break } }
if($p -and -not $p.HasExited){ Stop-Process -Id $p.Id -Force }
"$etat en $([int]((Get-Date)-$t0).TotalSeconds) s"

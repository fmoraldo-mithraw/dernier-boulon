# dessine la fenetre de l'installateur dans une image, sans l'afficher
param($Exe,$Dossier,$Langues='fr,de,ru')
Add-Type -AssemblyName System.Windows.Forms,System.Drawing; [Windows.Forms.Application]::EnableVisualStyles()
$a=[Reflection.Assembly]::LoadFrom($Exe); $b=[Reflection.BindingFlags]'NonPublic,Public,Static,Instance'
foreach($l in $Langues.Split(',')){ $a.GetType('T').GetField('Langue',$b).SetValue($null,$l); $f=[Activator]::CreateInstance($a.GetType('Fenetre'),$b,$null,@($Dossier),$null); $f.StartPosition='Manual'; $f.Location=New-Object Drawing.Point(-4000,0); $f.ShowInTaskbar=$false; $f.Show(); [Windows.Forms.Application]::DoEvents(); $i=New-Object Drawing.Bitmap($f.Width,$f.Height); $f.DrawToBitmap($i,(New-Object Drawing.Rectangle(0,0,$f.Width,$f.Height))); $i.Save("E:\hd2d-essai\vues\fen_$l.png"); $f.Dispose() }

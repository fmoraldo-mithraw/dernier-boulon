cd /e/hd2d-essai/sfall/sfall/HLSL/HD2D; F="/c/Program Files (x86)/Windows Kits/10/bin/10.0.26100.0/x86/fxc.exe"; rc=0
for e in vs vsf flame decode base lamp down up blur final talk; do ( p=ps_3_0; case $e in vs*) p=vs_3_0;; esac; MSYS2_ARG_CONV_EXCL='*' "$F" /nologo /O3 /T $p /E $e /Vn hd2d_$e /Fh $e.h hd2d.hlsl > $e.log 2>&1 || { echo "== $e"; grep -E "error" $e.log | head -5; } ) & done; wait
ls *.h | wc -l

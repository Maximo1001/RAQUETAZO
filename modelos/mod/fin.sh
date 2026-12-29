# fin.sh id... : recolores, retrato e icono (el modelo ya esta hecho)
cd /home/claude/mod; bash /home/claude/t/srv.sh; L=""; for i in "$@"; do [ $i = maximo ] && continue; python3 recolor.py $i | cut -c1-60; for k in 0 1; do [ -f /home/claude/rk5/assets/${i}_s$k.bin ] && L="$L ${i}_s$k"; done; done; bash /home/claude/meshopt/pon.sh $L | grep -v TOTAL | wc -l
cd /home/claude/t; timeout 550 python3 guarda.py /tmp/caras.jpg "$@" 2>&1 | grep -v KHR | tail -3; cd /home/claude/meshopt && node junta.mjs >/dev/null

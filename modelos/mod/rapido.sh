# rapido.sh id... : receta + suma y empaqueta, sin fotos
for i in "$@"; do cp /home/claude/bak/recetas40/$i.py /home/claude/fig/p/$i.py; printf "\nimport sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'$i')\n" >> /home/claude/fig/p/$i.py; done
cd /home/claude/fig; for i in "$@"; do (python3 juego2.py $i $i > /tmp/h_$i.log 2>&1; grep -aH "Error" /tmp/h_$i.log | tail -1) & done; wait; bash /home/claude/meshopt/pon.sh "$@" | grep -v TOTAL

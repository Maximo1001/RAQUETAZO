# suma.sh id... : receta vieja + piezas nuevas de m_<id>
for i in "$@"; do cp /home/claude/bak/recetas40/$i.py /home/claude/fig/p/$i.py; printf "\nimport sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'$i')\n" >> /home/claude/fig/p/$i.py; done; bash /home/claude/mod/hoja.sh "$@"; for i in "$@"; do grep -a "Error" -B3 /tmp/h_$i.log | tail -4; done

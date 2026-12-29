# nuevo.sh id... : instala la receta puente y saca la hoja
for i in "$@"; do echo "import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.trae(sys.modules['taller'],'$i')" > /home/claude/fig/p/$i.py; done; bash /home/claude/mod/hoja.sh "$@"

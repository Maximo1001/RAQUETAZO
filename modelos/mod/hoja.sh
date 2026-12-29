# hoja.sh id... : modelo -> juego, paquete y foto de gestos + golpes en /tmp/<id>_g.jpg
cd /home/claude/fig; bash /home/claude/t/srv.sh
for i in "$@"; do (J="juego2.py $i"; [ $i = rumi ] && J="juego.py rumi2"; python3 $J $i > /tmp/h_$i.log 2>&1; grep -a "PIEZAS\|TRI\|Error" /tmp/h_$i.log | tail -3; grep -a "line [0-9]*, in" /tmp/h_$i.log | tail -2) & done; wait
bash /home/claude/meshopt/pon.sh "$@" | tail -n 3; cd ../t; for i in "$@"; do timeout 250 python3 uno.py $i golpes gestos 2>&1 | grep -v KHR | tail -2; convert \( /tmp/u_gestos.png -crop 1760x440+0+0 +repage \) \( /tmp/u_golpes.png -crop 1500x300+0+0 +repage -resize 1760x \) -append -resize 1300x /tmp/${i}_g.jpg; done

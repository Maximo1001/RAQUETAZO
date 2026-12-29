# ver_j.sh id : construye el jefe y saca reposo, furia y rugido -> /tmp/gd.jpg
cd /home/claude/fig; python3 jefe.py $1 > /tmp/j_$1.log 2>&1; grep -E "TRI|DEMAS|Error" /tmp/j_$1.log; grep -B4 -E "^[A-Za-z]*Error" /tmp/j_$1.log | cut -c1-300 | tail -5; cd /home/claude/t
python3 gig.py "ids=$1&n=1" /tmp/gd1.png >/dev/null; python3 gig.py "ids=$1&n=1&f=2&g=${2:-ruge}&t=${3:-45}" /tmp/gd2.png > /dev/null; convert /tmp/gd1.png /tmp/gd2.png +append -resize 1700x /tmp/gd.jpg

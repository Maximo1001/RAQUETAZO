# hacer.sh id... : modelo + cara (en paralelo)
for q in "$@"; do python3 /home/claude/fig/lint.py /home/claude/fig/p/$q.py; done
cd /home/claude/fig; for i in "$@"; do (python3 juego2.py $i $i > /tmp/h_$i.log 2>&1; echo "$i: $(grep -a 'TRI' /tmp/h_$i.log | cut -c1-24) $(grep -a 'Error' /tmp/h_$i.log | tail -1) $(grep -a 'line [0-9]*, in <module>' /tmp/h_$i.log | tail -1)") & done; wait
sed -i "/const NUEVOS/s/new Set(\[.*\]);/new Set([$(ls p/*.py | grep -v __ | xargs -n1 basename | sed "s/\.py//;s/.*/'&'/" | paste -sd, ),'rumi']);/" /home/claude/rk5/js/nuevos.js

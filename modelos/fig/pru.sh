# pru.sh id : construye y saca hoja grande en /tmp/g1.png
bash /home/claude/t/srv.sh
python3 /home/claude/fig/lint.py /home/claude/fig/p/$1.py
cd /home/claude/fig; bash hacer.sh $(echo $1|tr , ' '); for i in $(echo $1|tr , ' '); do grep -a "Error\|File \"$i\|vacio\|tela \|lazos" /tmp/h_$i.log|cut -c1-300|tail -8; done; cd ../t; python3 gra.py /tmp/g1.png $1 1
for i in $(echo $1|tr , ' '); do python3 - $i <<'P'
import re,sys
t=open(f'/tmp/h_{sys.argv[1]}.log',errors='ignore').read()
if 'ajustes' in t: i=t.index('ajustes');L=re.findall(r"([\wñ~]+) (\d+) ",t[i:]);print(sorted([(int(b),a) for a,b in L if a!='VERT'],reverse=True)[:14])
P
done

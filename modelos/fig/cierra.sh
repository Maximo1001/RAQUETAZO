# cierra.sh id : reconstruye, guarda retrato e icono y el .blend
cd /home/claude/fig; bash /home/claude/t/srv.sh; bash hacer.sh $1; cd ../t; python3 uno.py $1 retrato guarda; cp /tmp/u_retrato.png /tmp/r_$1.png; cd ../fig; python3 blendea.py $1 2>&1 | grep -a "GUARD\|Error"; rm -f /mnt/user-data/outputs/modelos/*.blend1

#!/bin/bash
# skin1.sh id k
cd /home/claude/fig; m=$1; SKIN=$2 timeout 900 python3 juego2.py $1 $1 > /tmp/s_$1_$2.log 2>&1; echo "$1:$2 $(grep -a TRI /tmp/s_$1_$2.log | cut -c1-24) $(grep -a 'AVISO' /tmp/s_$1_$2.log | cut -c1-200 | tr '\n' ' ') $(grep -a 'Error' /tmp/s_$1_$2.log | tail -1 | cut -c1-160)" >> /tmp/skins_hechas.txt

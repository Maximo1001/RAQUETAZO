#!/bin/bash
cd /home/claude/fig; timeout 900 python3 juego2.py $1 $1 > /tmp/h_$1.log 2>&1; echo "$1 $(grep -a TRI /tmp/h_$1.log|cut -c1-24) $(grep -a Error /tmp/h_$1.log|tail -1|cut -c1-200)" >> /tmp/masb.txt

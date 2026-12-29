# ver1.sh id : construye; solo hay imagen /tmp/g.jpg si ha salido bien
cd /home/claude/fig; rm -f /tmp/g.jpg; R=$(bash pru.sh $1 2>&1 | grep -v "^tela" | tail -4 | cut -c1-420); echo "$R"; if echo "$R" | grep -q "Error"; then cp /home/claude/fig/no.jpg /tmp/g.jpg; else convert /tmp/g1.png -resize ${2:-1300}x /tmp/g.jpg; fi

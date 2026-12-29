set -e
S=/home/claude/rk5;D=/home/claude/pub7;rm -rf $D;rm -f $S/assets/m/*;node /home/claude/meshopt/junta.mjs;mkdir -p $D/css $D/assets/m
cp $S/index.html $D/;cp $S/css/{style,historia,pista,hud,menu}.css $D/css/;cp -r $S/js $D/js
cp $S/assets/{fx.png,mo.json,sfx.json,crowd.png,gente.png,ico.png,copas.png,ico.json,raq.png,hist_portada.webp} $S/assets/arena_*.png $S/assets/zona_*.webp $D/assets/
for d in p face carga fonts zona;do mkdir -p $D/assets/$d;cp $S/assets/$d/* $D/assets/$d/;done
cp $S/assets/m/*.json $D/assets/m/

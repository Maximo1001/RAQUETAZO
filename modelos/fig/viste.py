"""Skins: viste a un personaje ya modelado. Repinta su ropa por familias, le cambia el estampado, retira tocado o capa si estorban y le cose complementos nuevos ajustados a su contorno real.
Se usa desde juego2.py con SKIN=k. Datos en skins.json (volcado de js/data/skins.js y percha.js)."""
import json,re,sys
import numpy as np
def aplica(TA,ID,K):
    if ID=='vespero':
        for o in [o for o in TA.OB if o['n'].lower().startswith(('corona','gemac','gemasc'))]: print('fuera',o['n']);TA.OB.remove(o)
        return
    g=vars(TA);J=json.load(open('/home/claude/fig/skins.json'));sk=J['o'][{'direte':'gemelos'}.get(ID,ID)][K];RA=J['R'];src=open('/home/claude/fig/viste_t.py').read();g['_SK']=(ID,K,sk,RA);exec(compile(src,'viste_t.py','exec'),g)

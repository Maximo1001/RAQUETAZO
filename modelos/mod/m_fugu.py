from kit import *
QUITA=tuple(k for k in OJOS if k!='globo')+('globoL','globoR','globo_','globo.','globo~');TOPE=6500;CARISMA={'cab': 1.48, 'ojo': 1.0, 'baja': 0.03, 'pecho': [1.26, 1.24], 'tripa': [1.42, 1.46], 'cadera': [1.28, 1.26], 'brazo': 1.32, 'mano': 1.34, 'pierna': 1.26, 'pie': 1.26}
def cara(col): Q=mirada(('#fffbe8','#f4e0a8'),('#4ae0d8','#0c5a7a'),'#0c1020',(18,48),0,pal('#8a5410','#c07c1c','#eca838','#ffd070','#fff0c0'),(.40,.40),(18,18),-.62,'#6a3c0c',1.02,.38)
PARTES=[cara]

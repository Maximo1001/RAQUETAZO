from kit import *
# La capitana de la guardia: escudo de la Corona a la espalda y pluma de mando.
TOPE=9000;CARISMA={'cab':1.08,'mano':1.12,'pie':1.12,'pecho':[1.06,1.04]}
BL,OR,GR,CR,NE='#e8ecfa','#f4c04a','#8a94b8','#b8203c','#1c2448'
def escudo(col):
    c=bk(0,.60,.095);P=[(-.19,.24),(-.10,.27),(0,.255),(.10,.27),(.19,.24),(.195,.02),(.15,-.14),(0,-.30),(-.15,-.14),(-.195,.02)];G=lamina(P,c,TRASERO,.018,CR,OR,.013);G+=lamina([(0,.255),(.10,.27),(.19,.24),(.195,.02),(.15,-.14),(0,-.30)],c+[0,.006,0],TRASERO,.018,NE);G+=lamina([(-.105,-.045),(.105,-.045),(.115,.060),(.055,.010),(0,.085),(-.055,.010),(-.115,.060)],c+[0,.022,0],TRASERO,.014,OR,'#fff0b0',.005);G+=[(*bola(c+V3(x,.040,z),.014,8,12),'#fff0b0') for x,z in((-.115,.066),(0,.094),(.115,.066))];G+=lamina([(-.105,-.085),(.105,-.085),(.105,-.062),(-.105,-.062)],c+[0,.022,0],TRASERO,.012,OR);pon('EscudoCorona',*une(G),'metal',ESP,imp=1.4)
PARTES=[escudo]
PEGA=.04

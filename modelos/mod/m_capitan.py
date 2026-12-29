from kit import *
# El heroe del barrio: propulsores caseros de lata y una red de cazar mariposas... pelotas.
TOPE=9000;CARISMA={'cab':1.10,'pecho':[1.16,1.12],'brazo':1.18,'mano':1.24,'pie':1.18}
RO,OR,GR,G2,AM='#ff7a2a','#ffcc4a','#c8d0e4','#6a7490','#ffe05a'
def latas(col):
    G=[];Q=[]
    for s in(1,-1):
        c=bk(s*.085,.62,.105);G.append(torno(c,[(0,-.135),(.044,-.135),(.050,-.125),(.050,.095),(.044,.105),(.030,.125),(0,.140)],m=22,cols=[G2,GR,RO,RO,GR,OR,OR]));G+=[(*aro(c+[0,0,z],np.eye(3),.0508,.0052,22,6),GR) for z in(-.06,.0,.06)];G.append(torno(c+[0,0,-.135],[(.024,0),(.046,-.040),(.042,-.040),(.018,-.004)],m=18,cols=[G2,GR,G2,G2]));Q+=llama(c+[0,0,-.170],-.19,.028,(RO,OR,'#fff6c0'),s+3)
    G.append((*tub([bk(-.09,.66,.10),bk(.09,.66,.10)],.014,8),G2));pon('Latas',*une(G),'metal',ESP,imp=1.4);pon('FuegoLatas',*une(Q),'luz',ESP)
PARTES=[latas]

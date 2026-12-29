from kit import *
# La herrera de la ciudadela: fuelle y tenazas a la espalda, con ascuas.
TOPE=8000;CARISMA={'cab':1.12,'brazo':1.16,'mano':1.24,'pie':1.18}
MA,M2,CU,OR,GR='#8a5428','#5a3418','#a83c2c','#f0b83c','#8a94b0'
def fuelle(col):
    c=bk(0,.58,.095);G=[];P=[(0,.21),(.09,.17),(.135,.06),(.12,-.06),(.055,-.16),(.022,-.20),(-.022,-.20),(-.055,-.16),(-.12,-.06),(-.135,.06),(-.09,.17)]
    for y,k in((.0,1.),(.075,1.)): G+=lamina([(a*k,b*k) for a,b in P],c+[0,y,0],TRASERO,.010,MA,OR,.0065)
    for j in range(4): G+=lamina([(a*(.90 if j%2 else .98),b*(.90 if j%2 else .98)) for a,b in P],c+[0,.014+.016*j,0],TRASERO,.007,CU if j%2 else '#7a2820')
    G+=[(*tub([c+[0,.037,-.19],c+[0,.037,-.31]],[.024,.011],12),OR),(*tub([c+[0,0,.20],c+[0,-.0,.31]],[.016,.013],9),M2),(*tub([c+[0,.075,.20],c+[0,.10,.30]],[.016,.013],9),M2)];pon('Fuelle',*une(G),'cuero',ESP,imp=1.4);pon('AscuaFuelle',*une(llama(c+[0,.037,-.32],-.09,.018,s=2)),'luz',ESP)
PARTES=[fuelle]
PEGA=.075

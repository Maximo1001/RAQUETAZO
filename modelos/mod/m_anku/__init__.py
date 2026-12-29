from . import cabeza as a,cuerpo as b,miembros as c
BASE=dict(g='m',mus=.90,peso=.12,pier=.65,hom=.55,cint=.55,H=.300,mano=.75,off=.93596,carisma={'cab':1.45,'ojo':1.32,'baja':.015,'pecho':[1.12,1.12],'tripa':[1.15,1.15],'brazo':1.15,'mano':1.18,'pierna':1.1,'pie':1.12})
CAB=((0,-.02,1.640),1.27)
GESTOS=dict(man=(0,-.045,1.815),par=(0,-.079,1.884))
PARTES=[a.cara,a.ojos,a.orejas,a.peluca,b.torso,b.collar,b.hombrera,b.toga,c.brazos,c.falda,c.papiro,c.cinturon,c.piernas,c.cola]

import sys,ast
N=['TP','sp','par','gr','HU','wf','wl', 'B', 'CADS', 'Esc', 'F', 'FB', 'H', 'HC', 'HU', 'Malla', 'O', 'OB', 'P', 'PIEL', 'PIEL2', 'PL', 'T', 'TAPA', 'W', 'X', 'Z', 'abierta', 'ala', 'alinea', 'anillos', 'antiparras', 'aro', 'arruga', 'baja', 'bandolera', 'barba', 'barba2', 'base', 'bestia', 'bigotes', 'bigotesA', 'bola_', 'bolsillo', 'bon', 'bota', 'boton', 'botonera', 'botones', 'bw', 'bz', 'c_abre', 'c_bajo', 'c_cuello', 'c_manga', 'cab', 'cabeza', 'cadena', 'cadera', 'caja', 'calza', 'camisa', 'capa', 'caraw', 'casco', 'cenido', 'cierra2', 'cierra_pelo', 'cinta', 'cinta_pelo', 'cinto', 'cinturon', 'circ', 'claro', 'cola', 'conv', 'coord', 'coraza', 'correa', 'corta_', 'cose', 'costura', 'cuelloB', 'cuelloV', 'cuello_', 'cuelloalto', 'cuer', 'cuerda_', 'cuernos', 'cuerpo', 'cuerpo_t', 'dedosR', 'dorso', 'elip', 'elipse', 'emblema', 'en', 'en_cabeza', 'engr', 'esc_cab', 'escamas', 'esfera_cab', 'espalda', 'estrella', 'falda', 'fijo', 'filo', 'flequillo', 'flor', 'frente', 'funda', 'funda2', 'gafas', 'garras', 'gestos', 'giro', 'gordo', 'gorra', 'guante', 'guantes', 'hocico', 'hombr2', 'hombreras', 'huesos', 'hw', 'lados', 'lana', 'lap_', 'lazos_', 'limpia_', 'mangas', 'marco', 'martilloG', 'mecha', 'mechas_caen', 'medias', 'melena', 'melena2', 'mete', 'mix', 'morro', 'moño', 'nor', 'norm_', 'normales', 'np', 'ojo3', 'ojos3d', 'orejas', 'oscuro', 'panel', 'pant', 'pantalon', 'parche', 'pegada', 'pelaje', 'pelo_punta', 'pelusa', 'perlas', 'perneras', 'pesos', 'pico', 'pie_', 'piel', 'pieles', 'pies', 'pinta_', 'piston', 'placa', 'placasB', 'pluma1', 'plumas', 'posa', 'prenda', 'puas', 'pw', 'pz', 'rama', 'reduce_', 'reparte', 'ribete', 'rodete', 'rot', 'ruido3', 'sin_calzado', 'sincuerpo', 'sobre', 'sobre_prenda', 'solapas', 'sombrea', 'sombrero', 'spl', 'suave', 'subdiv_', 'sup', 'tapa_campo', 'target', 'telaB', 'termina', 'tirabuzon', 'tobillo', 'top', 'torno', 'torso', 'tramo', 'trenza', 'tri_', 'tubo', 'tuercas', 'une', 'une_m', 'vendas', 'ventosas', 'z0', 'zapato', 'zona', 'zonas_']
t=ast.parse(open(sys.argv[1]).read());m=set()
class V(ast.NodeVisitor):
    def visit_FunctionDef(s,n): 
        if n.name in N: m.add('def '+n.name)
    def visit_Lambda(s,n): pass
    def visit_ListComp(s,n): pass
    def visit_GeneratorExp(s,n): pass
    def visit_Name(s,n):
        if isinstance(n.ctx,ast.Store) and n.id in N: m.add(n.id)
V().visit(t)
if m: print('PISA:',sorted(m))

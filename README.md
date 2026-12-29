# RAKETAZO

Tenis arcade en pixel art 3D para navegador: 73 personajes, 12 estadios, siete copas por eliminatorias, jefes, modo en primera persona y un mundo de diez zonas unidas por caminos. Hecho con JavaScript y Three.js, sin compilar nada.

## Modo historia

«El Anillo de las Tres Diosas». Completa: prólogo, cuatro capítulos y vida después del final. El valle nómada de Andaluna, la ciudad redonda de Altacorona, el Coliseo y el castillo por dentro, la Umbría, ocho jornadas de liga, eliminatorias, siete sellos y la historia de Maximo y Rumi con sus ocho citas. Al terminar se sigue jugando: cada día trae planes con la gente de la ciudad. El guion completo, con destripes, y la guía de calidad están en `docs/`.

## Jugar en local

Los módulos de JavaScript necesitan un servidor; abrir `index.html` con doble clic no funciona.

```
python -m http.server 8000
```

Y luego `http://localhost:8000`. Hace falta conexión: Three.js y las fuentes se cargan de internet.

## Controles

| Tecla | Paseando | En partido |
|---|---|---|
| WASD o flechas | Caminar | Moverse |
| Mayús | Correr | Acelerón |
| E | Entrar, hablar, usar | Técnica del elemento |
| J K L I O | | Liftado, plano, cortado, dejada, globo |
| Espacio | | Súper golpe |
| M | Menú | |

En móvil se juega tocando la pantalla.

## Dónde está cada cosa

- `js/hist/`: modo historia (guion, escenas, zonas, música y ranking)
- `js/game.js`, `js/match.js`, `js/physics.js`: partido, reglas y pelota
- `js/lod.js`: lo que se simplifica cuando está lejos o el equipo va justo
- `js/arenas*.js`, `js/court.js`: estadios
- `js/hub.js`: la plaza
- `js/mundo.js`, `js/zonas.js`, `js/zonas2.js`, `js/desierto.js`: el mundo, sus minijuegos y sus zonas
- `js/ui*.js`, `js/hudpx.js`, `js/menupx.js`, `css/`: menús y marcador
- `js/data/`: personajes, diálogos, encargos, raquetas, premios
- `js/nuevos.js`, `assets/m/`: modelos de los personajes y jefes, con versión ligera para cuando están lejos
- `assets/`: retratos, fondos, sonidos y animaciones
- `modelos/`: recetas y herramientas con las que se hacen los modelos. Los archivos de Blender están en la rama `modelos`

La partida se guarda en el navegador (`localStorage`), así que es distinta en cada dispositivo y en cada dirección web.

## Créditos

Animaciones base: Mesh2Motion (CC0). Cuerpo base de los personajes: MakeHuman (CC0). Sonidos: SFX Kit by Wyzowl (CC0). Motor: three.js (MIT).

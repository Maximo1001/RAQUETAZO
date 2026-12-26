# RAKETAZO

Tenis arcade en pixel art 3D para navegador: 73 personajes, 12 estadios, siete copas por eliminatorias, jefes, modo en primera persona y un mundo de diez zonas unidas por caminos. Hecho con JavaScript y Three.js, sin compilar nada.

## Modo historia

«El Anillo de las Tres Diosas». Jugables el prólogo y los capítulos uno, dos y tres: el valle nómada de Andaluna, la ciudad redonda de Altacorona con sus cinco barrios de fuera, el Coliseo por dentro, el mapa abierto de la Umbría (bosque, lago, campamento orco, forja, mercadillo goblin y aldea de elfas oscuras), las ocho jornadas de la liga, la historia de Maximo y Rumi con sus ocho citas, misiones, secretos y cinco sellos. El guion completo, con destripes, está en `docs/historia.md`.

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
- `js/ui*.js`, `css/style.css`: menús y marcador
- `js/data/`: personajes, diálogos, encargos, raquetas, premios
- `assets/`: retratos, fondos, sonidos y animaciones

La partida se guarda en el navegador (`localStorage`), así que es distinta en cada dispositivo y en cada dirección web.

## Créditos

Animaciones base: Mesh2Motion (CC0). Sonidos: SFX Kit by Wyzowl (CC0). Motor: three.js (MIT).

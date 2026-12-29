# Taller de personajes

Aquí está todo lo que hace falta para volver a crear o retocar los modelos del juego. Los archivos de Blender ya montados están en la rama `modelos`.

| Carpeta | Qué hay |
|---|---|
| `fig/p/` | Una receta por personaje: cuerpo, cara, pelo, ropa y complementos |
| `fig/j/` | Los siete jefes |
| `fig/taller.py`, `esculpe.py`, `ropa.py` | Herramientas comunes: cuerpo base, escultura, telas |
| `fig/skins.json`, `viste_t.py` | Las skins: colores, estampados y más de sesenta complementos |
| `empaqueta/` | Comprime cada modelo y prepara su versión ligera |

## Cómo se hace un personaje

1. Se escribe `fig/p/<id>.py`.
2. `bash hacer.sh <id>` lo lleva al esqueleto del juego.
3. `node empaca.mjs <id>` crea el modelo completo y el ligero; `node junta.mjs` los deja en `assets/m`.
4. `python3 blendea.py <id>` guarda el `.blend` con piezas, colores y huesos.
5. Una skin: `SKIN=0 python3 juego2.py <id> <id>` y se empaqueta como `<id>_s0`.

Los jefes usan `jefe.py` y `blendj.py`. Rumi tiene receta propia: `rumi2.py`, `juego.py` y `blendr.py`.

Hace falta Python con `bpy`, `numpy`, `scipy` y `Pillow`, y Node con `meshoptimizer`. Las rutas de los guiones apuntan a `/home/claude/fig` y `/home/claude/rk5` (la carpeta del juego): hay que cambiarlas si se mueven.

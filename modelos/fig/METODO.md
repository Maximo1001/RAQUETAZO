# Un personaje nuevo, paso a paso
1. Modelo: <id>2.py (cuerpo, prendas `mete`, pelo con cadenas CA, falda/capa con cadenas). Cara: atlas de 6 gestos (cara2.py).
2. `python3 juego.py <modulo> <id>` -> assets/<id>.bin (esqueleto del juego, cadenas, AO). Tope ~30.000 triangulos.
3. Añadir el id a NUEVOS (js/nuevos.js). Manos reales, telas.js y aparta() van solos.
4. Pruebas: gol5.py (golpes.html, anima.html, trajes 0-3), gest5.py (gestos y primeros planos), v1.py (partido), v2.py (escena).
5. Retratos, iconos (iconos.py/raqat.py), trajes especiales, y borrar la receta vieja de gira.js/cast. Subir por tandas.
Pendiente comun: trajes 4+ siguen con el modelo antiguo; abrazos/besos se rehacen cuando los dos personajes son nuevos.

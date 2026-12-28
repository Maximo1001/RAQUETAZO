# El Anillo de las Tres Diosas

Guion y estructura del modo historia. Duración prevista: entre dos y tres horas. El prólogo y los capítulos uno y dos ya se pueden jugar.

> Este documento destripa la historia entera.

## Reparto

| Quién | Papel |
|---|---|
| **Maximo** | Veinte años, de Andaluna. Aprendió contra una pared. Se desbloquea para todo el juego al acabar la historia. |
| **Rumi** | Veintidós años. Choca con Maximo el primer día y se enamora sin remedio. Le llama amorcito, mi vida y bombón, y le acompaña por la ciudad. |
| **Kairós** | El maestro. Anciano de los caminos, con los ojos vendados con una cinta roja. Llegó a la final hace diez años. Esa final ya no existe. |
| **Lucian Véspero** | Rey de Altacorona. Elegante, encantador y peligroso. Roba el tenis de los que pierden. Fue el primer alumno de Kairós. |
| **Baobab** | Entrena a Maximo y reparte los puntos de mejora. |
| **Tía Fragua** | Vende raquetas y ropa. Llora sin saber por qué. |
| **Don Samovar** | Cuida a los que se han vaciado. |
| **Barón Cuervo** | Trae las invitaciones en su nave negra y se lleva las raquetas. |
| **Yaya Luna, Nono, Tundra, Borrego** | La familia de Andaluna. |

## El misterio

Andaluna es un pueblo nómada: sigue al agua, y la luna va detrás. Un día el manantial se cierra con cristal negro y pronuncia el nombre de Maximo. El sello de la invitación al torneo es del mismo cristal.

La final de hace diez años está borrada. Las actas dicen que no se disputó. Cada testigo recuerda algo distinto: que llovía dentro, que la bola no botó, que empezó y acabó a las 7:43. El reloj del Coliseo sigue parado en ese minuto.

Lo que pasó: Kairós ganó, no pidió nada y se encerró en el anillo como cerrojo, para que no pudiera abrirse. Véspero lleva diez años llenándolo de tenis ajeno para recuperarlo. No es solo ambición: no supo dejar ir la bola.

## Capítulos

1. **Los que juegan** (hecho). Andaluna, la nave negra, Altacorona, jornadas 1 y 2, la taquilla que nadie más ve, la noche del Coliseo y el sello de Peñón.
2. **Los que se vacían** (hecho). Jornadas 3 a 5, tres finales distintas, Duna, la cena, lo que le pasa a Rumi, Vendaval y el minuto que faltaba.
3. **Los de fuera** (hecho). Jornadas 6 a 8. Se abre la puerta sur y aparece la Umbría. Véspero fue un niño con miedo a la oscuridad que las elfas de la seda acogieron un invierno; Kairós lo encontró peloteando contra el lago. Sellos de Leviatán e Ignívoro. Rumi recupera el revés.
4. **Eliminatorias.** Octavos, cuartos y semifinal. Sellos de Glaciar y Penumbra. Con el sexto, al anillo empieza a dolerle a su dueño. El castillo se abre.
5. **La final.** Dos caminos.

## Maximo y Rumi

Ella está enamorada desde el primer choque. Él tarda, y lo suyo avanza con la historia:

- Capítulo uno: beso en la mejilla tras la primera victoria, la mano en el túnel y la noche frente al castillo. Al final él mismo dice que es su novio.
- Capítulo dos: la cena, el día en que ella lo olvida todo menos a él y el primer beso, a las tres y diez, junto a la fuente de las Diosas.
- Capítulo tres: él intenta decir «te quiero» y le sale «te oigo». Lo consigue en el embarcadero. Rumi conoce a la Yaya y recibe su propio cazo.
- Ocho citas opcionales, marcadas con un corazón: cinco en la ciudad, una en la Umbría y dos en Andaluna. El Diario lleva la cuenta.

Lirén, aprendiza de la seda, también se enamora de Maximo. No es un triángulo: él se lo dice con claridad, ella lo entiende y acaba siendo amiga de los dos.

## Finales

- **El ganador.** Maximo gana la final y pide los tres deseos. Se cumplen. Algo se queda sin decir.
- **El verdadero.** Si se completan todas las misiones antes de la final, los siete sellos abren la mano de Véspero, Kairós sale y el tenis vuelve a cada uno.

## Reglas

- Perder no castiga: se repite, con un consejo, y el rival afloja un poco cada vez.
- El ranking juega los treinta y dos partidos de cada jornada.
- Cinco atributos: potencia, control, velocidad, saque y aguante. Suben con puntos y con el equipo.
- La historia tiene moneda propia, las coronas. No se mezcla con los soles.
- Secretos repartidos por la ciudad: ocho lunas de tiza, cinco carteles y tres campeones olvidados. En la Umbría: siete piedras escritas por Véspero de niño, ocho cofres, cinco capturas en el lago y una isla a la que solo se llega remando.
- En los barrios de fuera de Altacorona: siete gatos, cinco cartas, cuatro pistas en casa del Barón, tres pigmentos, ocho cofres y un campo de entrenamiento. Repartir las cartas abre los atajos por los tejados.
- En Andaluna: cinco cabritas, cinco placas del camino, cinco cofres y el manantial viejo. Desde el capítulo tres se puede volver por el oeste de la Umbría.

## Dónde está cada cosa

| Archivo | Qué hay |
|---|---|
| `js/hist/guion.js` | Pasos, misiones, tienda, secretos y lo que dice cada vecino |
| `js/hist/cap1.js`, `cap2.js`, `cap3.js` | Escenas de cada capítulo |
| `js/hist/amor.js` | Lo de Maximo y Rumi, las citas, Lirén, Tizne y Aldaba |
| `js/hist/extra.js` | Colecciones, misiones y atajos de la ciudad y de Andaluna |
| `js/hist/arrabal.js`, `andaluna.js` | Los barrios de fuera de la muralla vieja y el valle de Andaluna |
| `js/hist/reparto.js` | Lirén, Aldaba, Tizne y Tola: modelo, rostro y gestos |
| `js/hist/atrezo.js` | Objetos y trucos de escena |
| `js/hist/cine.js` | Cámara, actores, bocadillos y rótulos |
| `js/hist/actua.js` | Gestos de actuación |
| `js/hist/obra.js`, `piezas.js` | Constructor de escenarios, texturas de píxel, sombras y cámara a la espalda |
| `js/hist/ciudadela.js`, `estadio.js`, `campamento.js` | Altacorona, el Coliseo por dentro y Andaluna |
| `js/hist/umbria.js` | La Umbría: terreno, río, lago, bosque, aldea y campamentos |
| `js/hist/exterior.js` | Misiones de fuera: tablones, setas, piedras, pan, cofres, pesca, hilos y duelos de clanes |
| `js/data/razas.js` | Los ocho personajes de los clanes: modelo, rostro, raqueta y carácter |
| `js/hist/aldeanos.js` | La gente de la calle y de las gradas |
| `js/hist/coliseo.js` | El Coliseo como pista de partido |
| `js/hist/historia.js` | Partida, objetivos, ranking, tienda, mejoras y Rumi como compañera |
| `js/hist/mapah.js` | Mapa pequeño |
| `js/hist/elenco.js`, `fichas.js` | Modelos, caras, raquetas e iconos |
| `js/hist/musica.js` | Un tema por lugar y por personaje |

## Capítulo cuatro: Los que se quedan

Quedan dieciséis. El rey ocupa el sitio de uno que se retira y entra en el cuadro por el otro lado.

- **Octavos, Quark.** El anillo intenta vaciar al robot y se atraganta: no practica, ejecuta. Primera pista de que hay cosas que no puede tragar. Nono avisa de que el cristal negro ha llegado a las tiendas.
- **Sexto sello, Mamut.** Dormía encima del agua, en el manantial viejo. La libreta cuenta que Kairós presentó a Véspero al pueblo como su hijo. Se fue a probar la corona y volvió un día tarde: el pueblo ya se había movido. La Yaya sigue poniendo su plato.
- **Cuartos, el Barón Cuervo.** El rey lo vacía después de quince años. Antes de olvidar, el Barón entrega la llave de servicio.
- **El castillo.** Sesenta raquetas con etiqueta, una mesa con dos platos, relojes parados a las 7:43 y un cuarto de niño con cuarenta y una luces. Véspero elige la semifinal.
- **Semifinal, Rumi.** Pide que juegue de verdad. El anillo no puede con ella: su revés lleva el mismo oro. Al atragantarse suelta el Ojo, que no guardaba la puerta: era la boca. **Séptimo sello.**
- **El anillo sin cerrojos.** Kairós puede salir, pero Véspero se pone el anillo para que no se vaya y empieza a tragárselo.
- **La final.** En el punto de campeonato Maximo no remata: pelotean hasta que la bola se para. La coge con la mano. Nadie gana, el anillo se rompe y todo vuelve a su dueño.
- **Después.** Véspero abre la fuente con la mano y cena en su plato. En primavera guiará al pueblo con Kairós. Maximo se queda en la casa rosa.

## Vida después del final

El corcho de casa ofrece tres planes al día y caben dos. Dormir pasa de día. Hay diecisiete planes, y con diez aparece la fiesta de la cinta.

## Final verdadero

Con todas las misiones hechas (menos «Vivir», que es de después), al acabar la fiesta salta la escena `verdad`: las tres diosas de la fuente conceden un deseo que no le cuesta nada a nadie. Si faltan misiones, la fuente se queda encendida, dice cuáles son y la escena se puede ver más adelante volviendo a ella. Premio: 1500 coronas y la raqueta «Saque, Bote y Red».

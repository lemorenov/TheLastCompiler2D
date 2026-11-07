# Entrega Claude 0.85 — Prólogo y final rediseñados: ritmo, cortes con la hora, elecciones y un cierre con consecuencias

- **Base:** 0.84, sin probar. Va sobre la 0.81, que el usuario probó el 5 de noviembre de 2026. Incluye de la 0.82 a la 0.84.
- **Versión entregada:** 0.85, en `entregas/claude_0_85/work/TheLastCompiler2D.yyp`.
- **Fecha:** 5 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Petición (hoja de ruta acordada)
> El prólogo y el final se sienten apresurados y poco naturales: la charla con Sofía, con Leo, el viaje, aparcar. Quiero una entrada con ritmo y un final «bien».

## Motor del guion (`scr_tlc_prologo`, reescrito)
- **Escenas con corte a negro:** al cambiar de escena (o en un salto de tiempo) aparece un corte a negro con la hora en grande, «5 DE NOVIEMBRE» y el lugar. Después la escena aparece. ENTER lo acorta.
- **Elecciones:**
  - se eligen con W/S o las flechas y se confirman con ENTER;
  - cada opción lleva a su rama del guion y puede dejar una marca que se recuerda después.
- **Líneas condicionales,** según tengas la credencial de Leo, hayas vencido al director o hayas elegido algo en el prólogo.
- **Casa y lobby jugables:** su diálogo es su bloque del guion, con las mismas elecciones.
- **La narración** («Sistema») ya no muestra el nombre de la voz, y se lee en otro tono.

## El prólogo (unas 60 líneas, antes 24)
| Hora | Escena | Qué pasa |
|---|---|---|
| 06:58 | **Dormitorio** (nueva) | El despertador, una sirena lejana y la radio con las primeras noticias de fiebre. |
| 07:00 | **Casa** (jugable) | Conversación más natural con Sofía (las tostadas, su hermana en el hospital, «trabaja desde casa»). **Elección:** «Cinco minutos contigo» o «Llego tarde». La televisión de la pared enseña las noticias (E). |
| 07:18 | **Viaje** | Ambulancias, semáforos en ámbar y un mensaje de Sofía. **Elección:** dejar las noticias o poner música (una canción de la universidad con Leo, cortada por el mensaje oficial). El tablero muestra la emisora elegida. |
| 07:35 | **Parqueadero** (nueva garita) | Don Rafael, el vigilante de la noche (el del cuaderno de P1), sigue allí: «tres ambulancias y una camioneta de dirección que entró sin registrarse». |
| 07:40 | **Lobby** (jugable) | Leo, sus bromas y su madre. **El director cruza el lobby con escolta.** Leo pide el carro; Alan le da las llaves de la plaza diecisiete. |
| 08:05 | **Oficina** | La mañana de trabajo. |
| 11:00 | **Simulacro** (nueva) | Megafonía: el personal de I+D baja a P2. |
| 11:24 | **Visita** (nueva) | Leo trae café de la máquina de P2, **tose** y cuenta que abrieron una ventilación durante el simulacro y que le duele la cabeza. |
| 13:10 | **Móvil** (nueva) | Mensajes: Sofía («los pacientes ya no reconocían a nadie») y Leo («me recuesto en la enfermería de P2»). El último mensaje de Alan nunca pasa a «leído». |
| 15:00 | **Brote** | La llamada de Leo («tengo tus llaves... voy por el carro»), golpes, un grito, el protocolo de contención, la puerta que se cierra y el mensaje de Sofía. |

**Continuidad:** las escenas de las 11 enlazan con lo que ya contaban las notas:
- el diario de Tomás: la ventilación sin filtros en el simulacro y el chico de la 5 con dos cafés;
- la nota de Leo: el dolor de cabeza desde el simulacro;
- la ficha de RR. HH.: fiebre a las 11:20;
- la cinemática de las cámaras: Leo junto al carro a las 15:52.

## El final (unas 28 líneas, antes 7-9)
| Hora | Escena | Qué pasa |
|---|---|---|
| 16:02 | **Carro** (nueva) | Las medicinas de la madre de Leo en el asiento. Con la credencial, Alan la deja sobre el tablero. **El motor se resiste:** «Girar la llave», tose y se apaga, algo golpea el cristal; «Girar la llave otra vez»… y arranca. |
| 16:05 | **Salida** (nueva) | La reja de emergencia del parqueadero B cede al tercer golpe. Afuera llueve. |
| 16:10 | **Ciudad** | Radio sin señal y cuarentena ampliada. La llamada a Sofía. |
| 16:24 | **Control militar** (nueva) | **Elección:** decir la verdad («usted no vio nada») o mentir («¿con ese parachoques?»). |
| 16:40 | **Casa** (de noche) | El abrazo. Con la credencial: la foto de Leo y el café por él. Sin ella: «vamos a cerrar la puerta». **Según el desayuno:** «me regalaste cinco minutos…» o «me debes una cena». |
| 21:00 | **Noticias** (nueva) | LabGit lo atribuye a una fuga química. **Según el director:** «hallado sin vida en su despacho» (si lo venciste) o «no ha sido localizado». |
| 23:58 | **Móvil** | Un número desconocido: «Sabemos que salió del edificio, ingeniero Miller… — Proyecto COMPILA». |
| — | Resumen | El resumen de la partida, y ENTER vuelve al título. |

- **El desayuno se recuerda:** se guarda en la partida (`global.llaves.prologo_desayuno`), así que el epílogo lo usa aunque cierres el juego entre medias.
- **Omitir:** TAB sigue omitiendo el prólogo o el epílogo, con confirmación.

## Archivos (sobre la 0.84)
- **GML:**
  - `scr_tlc_prologo`: reescrito (datos, motor, escenas nuevas, cortes y elecciones);
  - `scr_tlc_casa`: diálogo con el motor, la televisión y la salida con `tlc_prologo_ir`;
  - `scr_tlc_lobby`: diálogo con el motor;
  - la versión, en el menú y en `options_windows.yy`.
- **Pruebas:**
  - `tools/test_prologo.cjs`: reescrito, 17 casos;
  - `tools/test_cine.cjs`: dos casos al día.
- **Diff:** `PARCHE_0_85.diff`, contra la 0.84.

## Pruebas
- **`test_prologo.cjs`:** 17 casos con entrada simulada sobre el GML real. Comprueba:
  - el despertador y los cortes, y que ENTER los acorta;
  - la casa jugable y las dos ramas con Sofía;
  - la salida, que pide hablar con Sofía y las llaves; la televisión es opcional;
  - la elección de la radio, la garita y el lobby (Leo, las llaves y el director);
  - las 11:00, las 11:24 y las 15:00, y la llegada a la oficina;
  - que el desayuno se recuerda;
  - omitir, la pausa y la vuelta al título;
  - ASCII y saltos a etiquetas existentes;
  - el epílogo completo y sus variantes (credencial, desayuno, director, verdad o mentira), sin escenas jugables.
- **`test_casa_geometry.cjs` y `test_lobby_geometry.cjs`:** pasan sin cambios. Los obstáculos no cambian; la televisión no tiene colisión.
- **`run_validation.py`** (en una copia temporal): **41 de 41 suites.**
- **Sin vistas previas:** esta vez no hay imágenes, porque las escenas se dibujan con código GML.

## Qué comprobar en GameMaker
1. **Partida nueva:** el despertador con el corte de la hora, la casa (prueba las dos respuestas a Sofía en dos partidas) y la televisión.
2. **Viaje:** las dos opciones de radio. El tablero muestra «104.1 FM CLÁSICOS» si eliges música.
3. **Garita, lobby y el director cruzando;** después las 11:00, las 11:24 y los mensajes de las 13:10.
4. **Ritmo:** que los cortes a negro no se hagan largos. Si lo son, se ajustan en `tlc_prologo_trans_total` (75 frames).
5. **Final:**
   - el arranque en dos intentos y el control militar (las dos opciones);
   - las noticias, venciendo y sin vencer al director;
   - el mensaje final.

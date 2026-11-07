# Entrega Claude 0.64 — Banco de 280 hackeos y los 14 profesores

- **Base:** 0.63 (en `entregas/claude_0_63/`, sin probar todavía). La 0.64 incluye la 0.62 y la 0.63.
- **Versión entregada:** 0.64, en `entregas/claude_0_64/work/TheLastCompiler2D.yyp`.
- **Fecha:** 3 de noviembre de 2026 · **Agente:** Claude.
- **Puntos de la visión del usuario:** 5 (notas de profesores, sala secreta y libro) y el nuevo banco de preguntas.
- **GameMaker:** **no ejecutado.**

## 1. Banco de hackeos nuevo
Sustituye los 18 retos anteriores.

- **Tamaño:** 280 retos en total, 20 por materia: 5 por cada dificultad (Fácil, Normal, Difícil, Profesional).
- **Nivel:** el de las preguntas es el de la dificultad elegida al empezar la partida.
- **Tres modalidades:**
  - **Selección múltiple**, con 4 opciones barajadas.
  - **Ordenar**, con 3 o 4 pasos barajados. Incluye ordenar líneas de código y consultas SQL.
  - **Respuesta escrita**: un término, un número, código Python, JavaScript o GML, comandos de Linux, Docker o Kubernetes, o una consulta SQL completa.
- **Respuestas escritas:**
  - Se aceptan respuestas alternativas (por ejemplo, `ORDER BY nombre` y `ORDER BY nombre ASC`).
  - No importan las mayúsculas, las tildes, los espacios repetidos, los espacios junto a símbolos ni el `;` final.
- **Materias** (las 11 de antes más las 3 nuevas):

  | Materia | Profesor | Piso |
  |---|---|---|
  | Fundamentos de programación | Anyela Lorena Orozco | P5 |
  | Programación con tecnologías web | José Albeiro Montes | P5 |
  | Ingeniería de software | Leonardo Bermon | P5 |
  | Diseño y desarrollo de videojuegos | Carlos Andrés Zapata | P5 |
  | Redes de datos | Luz Ángela Aristizábal | P4 |
  | Sistemas operativos | Ana Lorena Uribe | P4 |
  | Gestión de tecnologías en la nube | César Augusto Palacios | P4 |
  | Bases de datos | Valentina Tabares Morales | P3 |
  | Auditoría de sistemas | Francisco Javier Valencia | P3 |
  | Gestión de proyectos | Luz Stella Cardona | P3 |
  | Arquitectura empresarial | Jheimer Julián Sepúlveda | P3 |
  | Minería de datos | Néstor Darío Duque | P2 |
  | Estructuras de datos | Mauricio Orozco | P2 |
  | Análisis y diseño de algoritmos | Eduardo José Villegas | P1 |

- **Qué materia pide cada puerta:**
  - **Puertas de las oficinas de los profesores** (10, todas electrónicas): la materia de su profesor.
  - **Resto de puertas electrónicas:** una materia del piso, elegida al azar. En P1 y en las salas sin lista, cualquiera.
  - **Persistencia:** el reto se elige una sola vez y se guarda con la puerta, así que no cambia en toda la partida. Cambia entre partidas.
- **Sin repeticiones:** dentro de una partida no se repite un reto de la misma materia y nivel hasta agotar sus cinco.
- **Ayuda progresiva:** sustituye a la explicación que antes daba la respuesta al primer fallo.

  | Fallo | Qué se muestra |
  |---|---|
  | 1.º | «Respuesta incorrecta» o «Revisa el paso n» |
  | 2.º y 3.º | Lo anterior, más la pista |
  | Desde el 4.º | La solución explicada |

  - **Ruido:** cada fallo sigue haciendo ruido y puede atraer infectados.
  - **Persistencia:** los intentos se guardan con la puerta, así que cerrar la terminal no reinicia la ayuda.
  - **Motivo:** con preguntas de nivel Profesional, una puerta obligatoria no debe bloquear la partida para siempre.
- **Terminal más ancha:** pasa de 380 a 600 px, para que quepan código en varias líneas, cuatro opciones y consultas largas.
- **Cajones del tutorial:** la linterna, el cuchillo y la llave conservan sus retos fijos y su ayuda inmediata.
- **Documento para revisar:** `BANCO_HACKEOS_0_64.md` recoge las 280 preguntas con su respuesta, pista y explicación.

## 2. Los 14 profesores
- **Contexto:** eran los invitados de LabGit a una jornada universidad-empresa el día del brote. Cada uno dejó una nota en una oficina de su piso.
- **Las notas:**
  - Cada una tiene la voz del profesor, algo de la historia del brote y un consejo sobre las cerraduras de su materia.
  - Cada una termina con **un fragmento de la clave**.
  - En el plano, la sala lleva el nombre del profesor (por ejemplo, «Auditoría interna / prof. Valencia»).
- **Contador:** aparece en el inventario (OBJETOS) como «Profesores n / 14». Cada nota nueva avisa con «Fragmento de clave archivado: n / 14».
- **Al leer la nota 14:**
  - ALAN_OS compila la clave **COMPILA_Y_VIVE**.
  - Suena una **puerta secreta**: sonido nuevo, `snd_tlc_secreto`, generado por código como los demás.
  - Se abre a distancia la **sala de profesores**, escondida bajo la sala de visitas de P1. Es la sala secreta 8 de 12.
- **El Compendio de los profesores:**
  - Está en esa sala y es un objeto clave: no ocupa casilla.
  - Mientras lo llevas, cada terminal muestra la solución en una línea dorada: «COMPENDIO: …».

## 3. Cambios de mapa
- **Puertas que pasan de normales a electrónicas:**
  - P5: 512, 513 y 514.
  - P4: 415.
  - P3: 315, 318 y 319.
  - P2: 203 y 219.
- **Puerta que ya era electrónica:** la 401 de P4, que ahora pide la materia de su profesora.
- **Oficinas con puerta de llave**, que no cambian: 511 (`;`), 312 (`{ }`) y 105 (`;`).
- **Oficina sin puerta propia:** el centro de datos 411.
- **Zona renombrada:** la 318, «Comunicación y marketing», pasa a ser «Oficina de proyectos».
- **P1:**
  - La sala de visitas 113 se reduce para hacer sitio a la sala de profesores.
  - La munición de MP5 que había en esa zona se mueve dentro de la sala de visitas.

## Cómo funciona (para aprender GameMaker)
- **El banco no se escribe a mano en GML.**
  - Está en `tools/hackeos/banco.py`, un archivo de datos fácil de leer.
  - `python tools/generar_hackeos.py` lo valida y escribe `scripts/scr_tlc_banco/scr_tlc_banco.gml`.
  - Para cambiar o añadir preguntas: se edita `banco.py` y se vuelve a ejecutar el generador.
  - Es el mismo método que el de los mapas.
- **Qué revisa el generador:**
  - la estructura del banco (14 × 4 × 5);
  - que haya ASCII solo (la fuente por defecto no garantiza tildes);
  - que los textos quepan en la terminal;
  - que no haya preguntas repetidas;
  - que las respuestas alternativas no se confundan entre sí.
- **`scr_generar_hackeo`:**
  - `scr_generar_hackeo(tema)` saca un reto de la materia sin repetir.
  - `tlc_hack_preparar()` baraja las opciones o los pasos y calcula la respuesta correcta.
  - `tlc_hack_respuesta()` es lo que muestra el Compendio.
- **`tlc_hack_normalizar()`**, en `scr_tlc_interaccion`, compara las respuestas escritas. Su copia en Python dentro del generador debe ser idéntica.
- **Partidas guardadas en la 0.63:**
  - Siguen cargando: el validador acepta los retos antiguos de 3 opciones y la bolsa antigua (un arreglo).
  - Las puertas que ya tenían reto lo conservan; solo las nuevas usan el banco nuevo.

## Archivos (sobre la 0.63)
- **Juego:**
  - Nuevos: `scr_tlc_banco` (script generado), `snd_tlc_secreto` (sonido) y su registro en el `.yyp`.
  - Modificados:
    - `scr_generar_hackeo` (reescrito);
    - `scr_tlc_interaccion` (terminal, normalización y pistas);
    - `scr_tlc_estado` (materia de cada puerta);
    - `scr_tlc_guardado` (validación);
    - `scr_tlc_diario` (14 notas y apertura de la sala);
    - `scr_tlc_fase2`, `scr_tlc_supervivencia`, `scr_tlc_visual` y `scr_tlc_hud` (Compendio y contador);
    - `obj_tlc_elemento/Step_0`;
    - `scr_tlc_mapa_datos` (generado);
    - versión en el menú y en `options_windows.yy`.
- **Tools:**
  - Nuevos: `hackeos/banco.py`, `generar_hackeos.py` y `test_profesores.cjs`.
  - Modificados:
    - `mapas/p1.py` a `mapas/p5.py`;
    - `test_hacks.cjs` (reescrito);
    - `generate_audio.py`, `test_audio_assets.py` y `test_audio_headers.py` (16 sonidos);
    - `test_mapa_runtime.cjs`.
- **Diff:** `PARCHE_0_64.diff`, sobre la 0.63, sin el WAV.

## Pruebas
- `run_validation.py`: **30 de 30 suites** (las 29 de antes más `test_profesores`).
- **`test_hacks` (12 casos):**
  - los 280 retos validan y sobreviven al guardado;
  - la respuesta correcta de selección cae en cualquiera de las 4 posiciones;
  - ordenar nunca llega ya resuelto;
  - cada solución y cada alternativa escritas son aceptadas, y las inventadas, rechazadas;
  - el nivel sigue a la dificultad;
  - la bolsa no repite;
  - las teclas 1 a 4 funcionan;
  - las pistas son progresivas;
  - el tutorial no cambia;
  - el guardado acepta lo antiguo y lo nuevo.
- **`test_profesores` (7 casos):**
  - las notas están en su piso y la zona nombra al profesor;
  - las 10 puertas piden la materia correcta;
  - los fragmentos forman COMPILA_Y_VIVE;
  - con 13 notas no se abre nada; la 14.ª abre la sala una sola vez y con sonido;
  - la sala es secreta y guarda el Compendio;
  - el Compendio es objeto clave;
  - el sonido está registrado.
- **`test_mapa_v2`:**
  - las 14 notas son alcanzables;
  - la sala de profesores es inaccesible hasta abrirse.
- **Límite:** las pruebas comprueban la lógica y la coherencia, **no la corrección académica de cada pregunta**. Esa revisión es humana: conviene que leas `BANCO_HACKEOS_0_64.md`.

## Qué comprobar en GameMaker
1. Nueva partida en **Fácil**: la puerta de la oficina 501 muestra «Materia | Fácil» y una pregunta de una materia de P5.
2. **Terminal:** con cuatro opciones se elige con 1 a 4. Una pregunta con código en varias líneas debe verse completa y sin solaparse con las opciones.
3. **Respuesta escrita con SQL** (P3, sala 319, Bases de datos): escribe la consulta con espacios y mayúsculas distintos y debe aceptarla.
4. **Fallar 4 veces seguidas:**
   - 1.º: aviso;
   - 2.º: pista;
   - 4.º: «Solución: …».
   Cierra la terminal y vuelve a abrirla: la ayuda se conserva.
5. **Notas:** lee una nota de profesor y comprueba el aviso «Fragmento… n / 14» y el contador del inventario.
6. **Sala secreta:** lee las 14 notas, recorriendo los pisos. Ubicación de cada nota:
   - P5: 511, 512, 513 y 514.
   - P4: 401, 411 y 415.
   - P3: 312, 315, 318 y 319.
   - P2: 203 y 219.
   - P1: 105.

   Con la 14.ª se debe oír el sonido nuevo y, en P1, abrirse un paso en la pared del fondo (sur) de la sala de visitas, a la derecha. No hay atajo de depuración para hacerlo más rápido.
7. **Compendio:** recógelo y abre cualquier cerradura; la línea dorada muestra la respuesta.
8. **Partida de la 0.63:** cárgala y comprueba que las puertas ya hackeadas siguen abiertas y que las que tenían reto conservan el suyo.

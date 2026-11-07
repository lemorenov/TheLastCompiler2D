# Entrega Claude 0.66 — Pantalla de título y menús al estilo de Resident Evil

- **Base:** 0.65 (en `entregas/claude_0_65/`, sin probar). La 0.66 incluye de la 0.62 a la 0.65.
- **Versión entregada:** 0.66, en `entregas/claude_0_66/work/TheLastCompiler2D.yyp`.
- **Fecha:** 3 de noviembre de 2026 · **Agente:** Claude.
- **Punto de la visión del usuario:** 3.
- **GameMaker:** **no ejecutado.**

## Qué cambia
Todo se dibuja por código en la GUI de 640 × 352: **no hay sprites nuevos**. Los logos de ASIGameStudios y LabGit siguen apareciendo antes, como hasta ahora.

### Pantalla de título
- **Escena:**
  - La **torre de LabGit de noche** sobre la silueta de la ciudad.
  - Casi todas las ventanas están apagadas; en P2, «donde empezó todo», una ventana roja parpadea.
  - En la antena hay una baliza intermitente.
- **Ambiente:**
  - lluvia oblicua;
  - **relámpagos** que iluminan la escena por un instante;
  - niebla baja que se desplaza;
  - viñeta en los bordes.
- **Logo:**
  - «THE LAST COMPILER» en grande, con un **fallo de imagen** ocasional (copias roja y cian desplazadas).
  - Debajo, una línea roja y «LABGIT / 15:09».
- **Texto y fundido:**
  - «PRESIONA CUALQUIER TECLA» con un pulso suave.
  - Abajo, el estudio, la universidad y la versión.
  - La pantalla aparece con un fundido desde negro.

### Menú principal
- **Presentación:** la misma escena, oscurecida, con el logo pequeño arriba. La opción elegida se marca con una barra roja degradada.
- **Opciones:**
  - **CONTINUAR:** carga la partida guardada **más reciente**. Si no hay ninguna, aparece apagada y el cursor la salta.
  - **NUEVA PARTIDA.**
  - **CARGAR PARTIDA.**
  - **EXTRAS.**
  - **OPCIONES:** volumen.
  - **CRÉDITOS.**
  - **SALIR.**
- **Descripción:** abajo, la de la opción elegida. Por ejemplo, «Retoma la partida guardada más reciente (ranura 2): Sala segura / P4…».
- **Fundido** corto al cambiar de pantalla.

### Dificultad
- Lista a la izquierda y, a la derecha, un panel con el nombre, un lema y tres líneas que describen **lo que hace realmente el código**:

  | Dificultad | Lema | Diferencias |
  |---|---|---|
  | Fácil | «Para vivir la historia» | Infectados lentos y débiles; guardado libre; hackeos básicos |
  | Normal | «La experiencia recomendada» | — |
  | Difícil | — | Infectados más resistentes; Leo embiste más lejos; cada guardado gasta un disco; hackeos avanzados |
  | Profesional | — | Daño máximo; la linterna gasta batería; guardado con disco; hackeos expertos |

### Extras, carga y créditos
- **Extras:** tres tarjetas con «???» hasta conseguir cada recompensa. Al desbloquearla se ven su nombre y su efecto. También muestra el traje actual y «E - Cambiar traje».
- **Cargar:** las tres ranuras con la misma estética.
- **Créditos:**
  - el equipo;
  - la universidad y las asignaturas;
  - **agradecimientos a los 14 profesores**.

## Cómo funciona (para aprender GameMaker)
- **Dónde está cada cosa:**
  - `scr_tlc_titulo` (script nuevo) tiene las funciones de dibujo y de entrada de cada pantalla.
  - `obj_gestor_partida` sigue coordinando todo y solo delega:
    - `Draw_64` llama a `tlc_titulo_draw`, `tlc_menu_principal_draw`, etc.;
    - `Step_1` llama a `tlc_menu_principal_input` y `tlc_menu_dificultad_input`.
- **Cómo sabe Continuar cuál es la partida más reciente:**
  - Cada guardado incluye ahora `marca: date_current_datetime()`, un número que crece con el tiempo.
  - La fecha en texto depende del idioma del sistema y no sirve para ordenar.
  - Las partidas anteriores, sin marca, cuentan como las más antiguas, pero se pueden continuar.
- **Fundidos:** `tlc_menu_fundido()` detecta el cambio de `global.menu` y dibuja un negro que se desvanece.
- **Relámpagos:** `tlc_titulo_relampago(t)` es determinista; el mismo instante da el mismo resultado.

## Archivos (sobre la 0.65)
- **Juego:**
  - nuevo: `scr_tlc_titulo` (y su registro en el `.yyp`);
  - modificados:
    - `obj_gestor_partida/Draw_64` y `Step_1`;
    - `scr_tlc_guardado` (marca de tiempo en el guardado y en la información de ranura);
    - `options_windows.yy`.
- **Tools:**
  - nuevo: `test_titulo.cjs`;
  - modificados: `test_fase1a.cjs` y `test_mapa_runtime.cjs`. Leían el menú «Otros» de `Draw_64`; ahora leen `tlc_menu_extras_draw` y comprueban lo mismo: tres «???», ninguna pista y líneas separadas al menos 20 px.
- **Diff:** `PARCHE_0_66.diff`.

## Pruebas
- `run_validation.py`: **32 de 32 suites** (las 31 de antes más `test_titulo`).
- **`test_titulo` (9 casos):**
  - Continuar elige la más reciente, omite las vacías y acepta partidas sin marca;
  - Continuar aparece apagado sin partidas y la navegación lo salta;
  - el cursor empieza en Continuar o en Nueva partida;
  - ENTER abre cada pantalla y ESC vuelve al título;
  - una carga fallida avisa y no rompe el menú;
  - las descripciones de dificultad coinciden con el código y ENTER empieza con el nivel elegido;
  - los relámpagos son breves;
  - la integración con el guardado, `Draw_64`, `Step_1` y el `.yyp` es correcta.
- Las partidas guardadas siguen cargando: el validador no exige campos nuevos.
- **Límite:** **no hay prueba visual.** La composición, los colores y la legibilidad solo se pueden juzgar en GameMaker.

## Qué comprobar en GameMaker
1. Arranca el juego. Tras los logos debe aparecer la torre bajo la lluvia, con relámpagos de vez en cuando y el logo con el fallo de imagen esporádico.
2. Pulsa una tecla:
   - **Sin partidas:** el cursor está en NUEVA PARTIDA y CONTINUAR aparece en gris.
   - **Con partidas:** el cursor está en CONTINUAR.
3. Recorre las opciones con W/S y lee la descripción de abajo.
4. **Nueva partida:** el panel de cada dificultad. Elige una y empieza.
5. **Continuar:** guarda en una sala segura, vuelve al título y comprueba que carga esa misma partida.
6. Extras («???»), opciones (volumen) y créditos (profesores).
7. **Legibilidad:** si algo se ve demasiado oscuro, los valores de oscurecimiento están en `tlc_titulo_fondo(…)` de cada pantalla (0.45 a 0.75).

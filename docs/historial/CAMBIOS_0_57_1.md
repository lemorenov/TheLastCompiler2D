# Entrega Claude 0.57.1 — Parche Fase 1a

- **Base:** provisional 0.57 (`../../work`, sin modificar)
- **Versión entregada:** 0.57.1, en `entregas/claude_0_57_1/work/TheLastCompiler2D.yyp`
- **Fecha:** 2 de noviembre de 2026 · **Agente:** Claude
- **GameMaker:** **no ejecutado.** Todo lo de abajo está comprobado con las suites de `tools/`, que no compilan GML.

## Cómo usar esta entrega

1. Haz una copia de seguridad de tu proyecto actual.
2. Abre `entregas/claude_0_57_1/work/TheLastCompiler2D.yyp` en GameMaker. Es la carpeta del proyecto completa, con el parche ya aplicado.
3. Otra opción es aplicar `PARCHE_0_57_1.diff` sobre una copia de `work/` y `tools/` (por ejemplo con `git apply` o a mano). El diff muestra cada línea cambiada.
4. Tras validarlo en GameMaker, promueve esta carpeta a nueva base (sustituye `work/` de la raíz) y registra la integración en la bitácora.

## Cambios en el juego (7 archivos)

### 1. P0-1 — El guardado ya no depende de cómo GameMaker lee `null`
**Archivo:** `scripts/scr_tlc_guardado/scr_tlc_guardado.gml` (función nueva `tlc_save_normalizar` y una llamada en `tlc_read_save`).

**Problema.** Las casillas vacías de la mochila valen `undefined`. Al escribir el archivo, `json_stringify` las convierte en `null`. Si al leer `json_parse` devuelve `pointer_null` en vez de `undefined`, la validación (`is_undefined(_v) || is_struct(_v)`) rechaza el archivo. Entonces **ningún guardado con casillas vacías funcionaría**, y `tlc_guardar` mostraría «No se pudo guardar».

**Arreglo.** Justo después de `json_parse`, `tlc_save_normalizar` convierte en `undefined` cualquier casilla que sea un puntero (`is_ptr`). Si GameMaker ya devolvía `undefined`, el cambio no hace nada. La validación posterior sigue siendo igual de estricta.

**Para aprender GML:** `pointer_null` es un valor de tipo puntero y no equivale a `undefined`. `is_undefined(pointer_null)` es `false`, así que hay que comprobarlo con `is_ptr()`.

### 2. P1-2 — Margen de 0,75 s al entrar en una sala
**Archivo:** `objects/obj_gestor_partida/Other_4.gml` (evento *Room Start*).

**Problema.** Los enemigos conservan su posición al salir de una sala, y varios puntos de entrada están a unos 16 px de una patrulla (el golpe alcanza a 19 px). Por eso se podía recibir daño nada más cruzar una puerta.

**Arreglo.** `if(instance_exists(_alan))global.invulnerable=45;` da 45 fotogramas de invulnerabilidad, solo en las salas donde hay jugador (no en el menú, el prólogo ni el final). Durante ese margen Alan parpadea, igual que tras recibir un golpe. Si ese aviso visual molesta, se puede cambiar por un margen invisible.

### 3. P1-3 — «N» tras morir conserva la dificultad
**Archivo:** `scripts/scr_tlc_hud/scr_tlc_hud.gml` (`tlc_panel_input`).

`tlc_nueva_partida()` reinicia `global.super` y la dificultad volvía a Normal. Ahora se guarda la dificultad antes del reinicio y se restaura después, igual que hace el menú de dificultad.

### 4. Textos que señalaban lugares equivocados
**Archivo:** `scripts/scr_tlc_mundo/scr_tlc_mundo.gml` (`tlc_cambiar_room`).

| Antes | Ahora |
|---|---|
| Busca el pase de recepcion tras la puerta del laboratorio. | Necesitas el pase de recepcion. Esta en cuarentena: laboratorio > enfermeria > cuarentena. |
| Necesitas la llave del archivo de recepcion. | Necesitas la llave del parqueadero. Esta en vigilancia, al este de recepcion. |
| ...llave del archivo de Alan y la tarjeta de P4. | ...llave del archivo de Alan y la tarjeta de mantenimiento. |

### 5. Menú «Otros» y versión visible
**Archivo:** `objects/obj_gestor_partida/Draw_64.gml`.
- Las líneas RPD (y=180) y Armadura Momo (y=185) se dibujaban encima una de otra. Ahora todas las líneas están separadas al menos 25 px.
- El título muestra «Version 0.57.1 - Fase 1» en lugar de «0.50». Se cambió con `tools/set_version.py 0.57.1`.

### 6. Dibujo del prólogo y epílogo protegido
**Archivo:** `scripts/scr_tlc_prologo/scr_tlc_prologo.gml` (`tlc_prologo_draw`).

`if(is_undefined(global.prologo))return;`. Al omitir el prólogo o salir del epílogo, `global.prologo` se libera antes de que `room_goto` cambie de sala. Si se dibujara un fotograma más, el juego se cerraría. Ahora sale sin dibujar.

### 7. Metadatos del ejecutable Windows
**Archivo:** `options/windows/options_windows.yy`.
- Compañía: «YoYo Games Ltd» → «ASIGameStudios - Universidad Nacional de Colombia».
- Descripción: «0.52.1...» → «The Last Compiler 2D - version academica 0.57.1 (Fase 1a)».
- Versión del archivo: 0.57.0.0 → 0.57.1.0.

## Cambios en las herramientas (`tools/`)

- `test_audio_headers.py`: usa `sys.executable` en lugar de `python3`. En Windows, `python3` es el alias de Microsoft Store y hacía fallar la suite.
- `test_domain.cjs`: añade el *mock* `is_ptr`, que necesita la nueva función de guardado.
- `test_fase1a.cjs` (nuevo): 9 pruebas de regresión del parche. Simula que GameMaker devuelve `pointer_null`. **Contra la 0.57 original, la primera prueba falla en `tlc_guardar(1)`**, lo que confirma que detecta el problema.
- `requirements.txt` (nuevo): `pillow` y `numpy`, que necesita `run_validation.py`.

## Pruebas ejecutadas

- `run_validation.py` en una copia aislada, con Pillow y numpy en un entorno virtual: **26 de 26 suites aprobadas.** Antes eran 24 de 25.
- `options_windows.yy` comprobado como JSON válido.
- `diff -rq` contra la 0.57: solo cambian los 7 archivos del juego y los 4 de `tools/` listados. No hay cambios de saltos de línea en el resto.

## Pendiente de comprobar en GameMaker (tú)

1. El proyecto abre y compila sin errores.
2. **Guardado:** nueva partida → TAB → Security → recoger la linterna → guardar en la ranura 1 → **cerrar el juego del todo** → abrir → cargar la ranura 1. Debe aparecer en Security con la linterna.
3. Al entrar en `rm_pasillo` desde las escaleras, Alan parpadea brevemente y no recibe daño en ese margen.
4. Menú → Otros: ningún texto se superpone.
5. Empezar en Difícil, morir antes de guardar → N → llegar a Security y guardar. La ranura debe decir «Dificil».
6. TAB → ENTER en el prólogo, y ENTER al final del epílogo: no hay error.

## Validación en GameMaker e integración (2 de noviembre de 2026)

- **El usuario abrió la 0.57.1 en GameMaker y confirma que funcionan las comprobaciones pedidas**, incluido guardar → cerrar el juego → abrir → cargar.
- Al abrir el proyecto, GameMaker **normalizó el formato** de 15 sonidos (`$GMSound v2`) y de 2 objetos (`obj_infectado`, `obj_tlc_elemento`, con propiedades `v2`). Usa comas finales y no cambia el contenido. También creó la carpeta vacía `work/datafiles`. Se conserva esta versión porque es la canónica para el motor.
- Por ese cambio de formato, `test_audio_assets.py`, `test_audio_headers.py` y `generate_audio.py` usaban `json.loads` estricto y fallaban. Ahora usan el mismo lector tolerante a comas finales que `validate_project.py`.
- **La 0.57.1 pasa a ser la base**: `work/` y `tools/` de la raíz. La 0.57 original está respaldada en `respaldos/base_0_57_original/`.
- Las 26 suites se aprueban sobre la raíz promovida. `PARCHE_0_57_1.diff` se regeneró contra el respaldo y ya incluye la normalización de GameMaker.
- `TheLastCompiler2D_Provisional_0_57.yyz` **sigue siendo la 0.57 antigua**. No lo importes como base.

## Fuera de esta entrega (siguientes pasos)

- Tercer refugio o puntos de control (P1-1).
- Pista de la llave de vigilancia en P5 (P1-4).
- Mejoras pedagógicas de los hackeos (E-1 a E-5 de `AUDITORIA_CLAUDE_0_57.md`).

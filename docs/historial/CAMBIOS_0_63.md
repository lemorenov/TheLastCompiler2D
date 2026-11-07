# Entrega Claude 0.63 — Inventario nuevo (estilo Resident Evil)

- **Base:** 0.62 (en `entregas/claude_0_62/`, todavía sin probar). La 0.63 la incluye.
- **Versión entregada:** 0.63, en `entregas/claude_0_63/work/TheLastCompiler2D.yyp`.
- **Fecha:** 2 de noviembre de 2026 · **Agente:** Claude.
- **Punto de la visión del usuario:** 9.
- **GameMaker:** **no ejecutado.**

## Qué cambia para el jugador
El panel de texto «MOCHILA» se sustituye por una pantalla completa con **tres pestañas**:

| Pestaña | Contenido |
|---|---|
| **OBJETOS** | Mochila de 12 casillas (4 × 3) con el **icono** de cada objeto y su cantidad. Debajo, la fila **OBJETOS CLAVE** (llaves, tarjeta, pase, fusible, módulos del núcleo, linterna táctica): solo aparecen los que tienes. A la derecha: electrocardiograma de salud, batería, arma equipada con cargador / reserva, armas conseguidas (la equipada resaltada, con su tecla 1-6), nombre y descripción de la casilla elegida, y contadores de Momo y secretos. |
| **ARCHIVOS** | Lista de todos los documentos leídos, con el texto completo del elegido a la derecha. Ya no hace falta volver a la nota en el escenario para releerla. |
| **MAPA** | El plano del piso (el mismo de antes). Si todavía no lo tienes: «No tienes el plano. Búscalo en la sala segura». |

### Controles
- **I**: abre el inventario en OBJETOS. **M**: lo abre directamente en MAPA.
- **Q / E** (o **Tab**): cambiar de pestaña.
- **Flechas**: elegir casilla. Desde la fila inferior de la mochila, abajo baja a los objetos clave; arriba vuelve.
- **ENTER**: usar (solo mochila). **O**: ordenar (solo mochila). Los objetos clave no se pueden usar ni ordenar por error.
- **I** o **ESC** cierran; **M** también cierra si estás en la pestaña MAPA.
- La ayuda de controles (H) se actualizó.

## Cómo funciona en GML (para aprender)
- `global.inv_tab` (0, 1, 2) y `global.inv_archivo` se reinician en `tlc_super_reset()`.
- `global.inv_cursor` sigue siendo 0-11 para la mochila, así que `tlc_usar_slot` y `tlc_inv_ordenar` no cambian. Los valores 12 en adelante señalan la fila de objetos clave.
- `tlc_inv_claves()` construye la lista de objetos clave a partir de `global.llaves`: no ocupan casilla, igual que antes.
- **Iconos a escala:** `tlc_inv_icono()` reutiliza los dibujos de los objetos del suelo (`tlc_visual_item`, `spr_f2_llave`). Para agrandarlos sin dibujos nuevos se aplica una matriz de escala con `matrix_set(matrix_world, matrix_build(...))` y se restaura con `matrix_build_identity()`. Así cada icono es idéntico al objeto que ves en el suelo.
- El dibujo está en `tlc_inv_draw()`, `tlc_inv_draw_objetos()` y `tlc_inv_draw_archivos()` (`scr_tlc_hud`). La entrada está en `tlc_inv_input()`.

## Archivos (sobre la 0.62)
- **Juego:**
  - `scr_tlc_hud` (entrada y dibujo del inventario; I y M);
  - `scr_tlc_supervivencia` (estado inicial de las pestañas);
  - `scr_tlc_diario` (texto de la ayuda de controles);
  - `obj_gestor_partida/Draw_64` y `options_windows.yy` (versión 0.63).
- **Tools:**
  - `test_inventario.cjs` (nuevo, 9 casos);
  - `test_diario.cjs` (mock de la constante `vk_tab`).
- **Diff:** `PARCHE_0_63.diff`.
- **Sin cambios** en rooms, guardado ni sprites.

## Pruebas
- `run_validation.py`: **29 de 29 suites** (28 + `test_inventario`).
- **`test_inventario`:** I abre OBJETOS y M abre MAPA sin aviso; cierre con I / ESC / M; ciclo de pestañas; lista de objetos clave; navegación de la cuadrícula con la fila clave y sin ella; ENTER y O no actúan sobre objetos clave ni desde ARCHIVOS; selección de documentos acotada; el panel antiguo ya no existe.
- Las pruebas son de lógica: **no comprueban cómo se ve**. La maquetación (tamaños, solapes de texto) solo se puede validar en GameMaker.

## Qué comprobar en GameMaker
1. **I** al empezar: las pestañas, la mochila vacía y «Ninguno todavía» en objetos clave.
2. Abrir los cajones de la oficina: linterna y cuchillo aparecen en el panel derecho; la batería se muestra.
3. Recoger vendas y munición: los **iconos** se ven nítidos y centrados en su casilla, y la cantidad abajo a la derecha.
4. Recoger una llave: aparece en OBJETOS CLAVE; bajar con las flechas hasta ella y leer su descripción.
5. **Q / E**: en ARCHIVOS aparecen las notas leídas y su texto completo (comprueba si alguna nota larga se sale del recuadro).
6. **M** sin plano y con plano.
7. Usar una venda con ENTER y ordenar con O, como antes.
8. Las teclas Q (cambiar arma) y E (interactuar) **no** deben actuar en el juego mientras el inventario está abierto.

# Entrega Claude 0.77 — Mapa v3: ascensores arriba en el centro, oficinas repartidas, sin vacío del atrio y un fantasma

- **Base:** 0.76, sin probar. Incluye la 0.75 (armas) y va sobre la 0.73 probada.
- **Versión entregada:** 0.77, en `entregas/claude_0_77/work/TheLastCompiler2D.yyp`.
- **Fecha:** 4 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Peticiones cubiertas
1. **Ascensores en la parte central superior de los 5 pisos**, y también del sótano para mantener la vertical.
   - **Núcleo común** (`tools/mapas/plantilla.py`), en las mismas coordenadas en todos los pisos:
     - una batería de 3 ascensores en el muro norte, con uno forzado;
     - el vestíbulo, abierto al pasillo norte;
     - al lado, la escalera de evacuación.
   - La escalera de servicio 524 sigue en la misma caja de la esquina sureste.
   - **Los ascensores no funcionan:** al pulsar el botón (E), un aviso dice que no hay energía y que hay que usar las escaleras.
2. **Oficinas que se hackean repartidas, no juntas:**

   | Piso | Puertas electrónicas |
   |---|---|
   | P5 | 501 (noroeste) · 519 (centro) · 513 (suroeste) · 512 (sur) · 516 (sureste) |
   | P4 | 401 NOC (norte) · 407 cuarto eléctrico (centro oeste) · 415 sysadmin (centro este) |
   | P3 | 318 (norte) · 319 biblioteca (centro oeste) · 307 depósito (centro este, abre al sur) · 315 (suroeste) |
   | P2 | 201 (noroeste) · 203 prototipos (centro) · 219 (sureste) |
   | P1 | 110 (noreste) · 116 sucursal bancaria (centro) |

   Las 10 oficinas de profesores conservan su materia y su piso.
3. **Ya no hay vacío negro del atrio:**
   - **P4:** la sala del lucernario pasa a ser una **sala de operaciones** con un lucernario pequeño de vidrio.
   - **P3:** el balcón pasa a ser **sala de lectura**, **biblioteca técnica** y un **mirador con suelo de vidrio**.
   - **P2:** la galería pasa a ser una **sala de espera y triaje** real, con la escalera mecánica a P1.
4. **Planta baja con contenido:**
   - **El vestíbulo es más compacto:** 44 × 37 baldosas; antes ocupaba medio piso, 69 × 37.
   - **Está más lleno:** recepción, torniquetes, columnas, sofás, bancos y plantas, la escalera mecánica y el monumento en su sitio de siempre.
   - **Salas nuevas alrededor:** kiosco y prensa, guardarropa (escondite), sala de exposiciones, sucursal bancaria (puerta electrónica) y sala de clientes.
5. **Despacho del director en un lugar natural:**
   - **Antes:** se entraba por un ascensor privado que había dentro de la oficina 521.
   - **Ahora:** está en la esquina noreste de P5 y se entra por una **puerta doble de nogal desde la antesala 520** (la secretaría), con la llave `{ }`.
   - El recibidor del despacho tiene la misma puerta para volver.
6. **Fantasma como easter egg,** en la **sala de rayos sellada de P2**, que es secreta.
   - Al acercarte, una figura pálida y translúcida flota junto a la camilla, susurra «no fue un accidente» y se desvanece.
   - No vuelve a aparecer en la partida (llave `fantasma_p2`).

Los planos de todos los pisos están en `docs/PLANOS_MAPA_V3.png`, y cada piso por separado en `docs/PLANO_<room>.png`. Se generan con `tools/vista_plano.py`; son vistas de diseño, no capturas de GameMaker.

## Qué se conserva
- **Llaves y orden de la campaña:** las mismas llaves y la misma cadena (tarjeta, llave de hemeroteca, fusible, llave de cuarentena, pase, módulos y monumento).
- **Contenido:** los mismos secretos, notas, Momo y salas seguras (S1-S4).
- **Atajos:** la evacuación P3 ⇄ P5, la escalera mecánica P1 ⇄ P2 y el montacargas.
- **Identificadores:** los de todos los elementos se mantienen, así que las partidas guardadas siguen siendo válidas.
  - **Riesgo:** una partida guardada en una sala cuya posición cambió puede aparecer en otro punto del piso. Al cargar se valida que la posición esté dentro del mapa.
- **Decoración:** se vuelve a generar sola con los planos nuevos. La renovación completa de la decoración es la siguiente entrega.

## Archivos (sobre la 0.76)
- **Tools:**
  - `mapas/plantilla.py` (nuevo): núcleo común;
  - `mapas/p5.py`, `p4.py`, `p3.py`, `p2.py` y `p1.py` reescritos;
  - `mapas/sotano.py` y `mapas/direccion.py` ajustados;
  - `vista_plano.py` (nuevo);
  - `test_mapa_v2.py`: la variable `MAPA_SOLO` permite validar piso a piso.
- **Generados:** `scr_tlc_mapa_datos`, la room `rm_direccion` (punto de inicio) y los `preview_*.txt`.
- **GML:**
  - `scr_tlc_mapa`: bloques `ascensores_n`, `evacuacion_s` y `despacho`, y el mueble `puerta_doble`;
  - `obj_tlc_elemento` (Step y Draw): elementos `ascensor` y `fantasma`;
  - `scr_tlc_interaccion`: `tlc_fantasma_step` y `tlc_fantasma_draw`;
  - `scr_tlc_diario`: pistas y planos con los números nuevos;
  - `obj_gestor_partida/Other_4`: textos de entrada a cada piso;
  - la versión, en el menú y en `options_windows.yy`.
- **Pruebas** (`test_mapa_runtime.cjs`):
  - núcleo arriba en el centro y alineado en los 5 pisos y el sótano;
  - botón de ascensor en cada piso;
  - sin vacío del atrio;
  - vestíbulo compacto.
- **Diff:** `PARCHE_0_77.diff`, contra la 0.76.

## Pruebas
- **Validador del mapa (`test_mapa_v2.py`, BFS):** 21 de 21 comprobaciones y **0 errores**. Comprueba el orden de las llaves, que todo sea alcanzable, que las puertas no queden tapadas, las llegadas entre rooms y los secretos.
- **`run_validation.py`** en una copia temporal: **38 de 38 suites**. No sustituye jugar en GameMaker.

## Qué comprobar en GameMaker
1. **Recorrido:** de P5 a P1 y al sótano por las escaleras 524; de cada sala segura, entrar y salir.
   - **En la llegada:** que no aparezcas dentro de un mueble ni de un muro.
2. **Vestíbulo de ascensores** en cada piso: el botón da el aviso; con la escalera de evacuación, el atajo P3 → P5.
3. **P5:** con la llave `{ }`, la puerta doble de la antesala 520 lleva al despacho y la puerta del recibidor te devuelve.
4. **P2, sala de rayos sellada** (secreta, junto a radiología): al entrar aparece el fantasma, susurra y se desvanece.
5. **P1:** el monumento, la escalera mecánica a P2 y el acceso de mantenimiento al sótano.
6. **Partidas guardadas:** carga una de la 0.76 o anterior y comprueba que Alan aparece en un lugar válido.

## Siguiente
Decoración y objetos nuevos (con libertad total), jefes por cinemática, prólogo y final rediseñados, notas al estilo RE y miedo constante.

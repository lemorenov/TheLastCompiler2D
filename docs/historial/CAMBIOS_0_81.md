# Entrega Claude 0.81 — Más objetos de los paquetes, suelo blanco y oficina de Alan redistribuida

- **Base:** 0.80, sin probar. Incluye de la 0.75 a la 0.80 y va sobre la 0.73 probada.
- **Versión entregada:** 0.81, en `entregas/claude_0_81/work/TheLastCompiler2D.yyp`.
- **Fecha:** 5 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Petición
> «siento que algunos están bien pero la gran mayoría de objetos siguen igual. Te pasé una gran cantidad de objetos, vuelve a revisarlos y úsalos. Distribuye bien los cajones de la oficina de Alan. Usa más objetos de la carpeta, por ejemplo los computadores y demás; no te limites, usa todo lo que más puedas. Con respecto al piso, no me gusta ese color; diría que es mejor algo con una textura blanca.»

## Qué cambia

### 1. Objetos adaptados: de 36 a 104 (`tools/adaptar_referencias.py` → `spr_tlc_ref`)
- **Láminas nuevas:** salen piezas de dos láminas que antes no se usaban, `7865bfb3…` (muebles de casa) y `49e5646f…` (oficina, baño y recreativas), y dos más de `0071d589…`.
- **Oficina:** computador con torre, monitor grande, monitor viejo, máquina de escribir, fax y teléfono. También ventilador, papelera, libros y trofeo.
- **Sillas y sofás:** cuatro sillas de oficina, silla de madera, silla azul y silla volcada, sillón negro y verde, y sofás verdes y de cuero.
- **Mesas y muebles:**
  - mesa de cristal, de vidrio, grande y con cajones, escritorio con TV y mesita;
  - armarios, librero, estante de libros, caja fuerte pequeña y taquillas.
- **Casa y servicios:** neveras (tres), microondas, cafetera, lavadoras (dos), lavabos (dos), inodoros (dos), urinario, botiquín, calefactor, escoba y buzón.
- **Dormir:** camas individual, doble, con mantas y deshecha.
- **Recreo:** recreativa, dos máquinas, pecera y altavoz.
- **Otros:** mochila, caja grande y tubo de laboratorio.
- **Mismo tratamiento de la 0.80:** recorte, fondo quitado, rejilla de 16 px, 12 colores, gradación de terror, contorno y desgaste.
- **Lienzo más grande:** 96 × 64 px, para piezas de hasta 6 × 3 baldosas.
- **Recortes descartados:** se quitaron ocho de la 0.80 que se veían mal.

### 2. Los muebles grandes del mapa se dibujan con estos objetos
- **Antes:** las mesas, archivadores, estanterías, sofás, camillas, mesas de reunión, consolas, CCTV, taquillas, cajas, lavabos, inodoros y recreativas del mapa se dibujaban con los módulos lisos de la 0.78.
- **Ahora:** cada mueble se **rellena con unidades adaptadas**.
  - **Cómo se elige la pieza:** primero la más ancha que cabe en su hueco; entre las del mismo tamaño, una variante distinta según la posición, para que no se repitan.
  - **Ejemplos:** una mesa larga se convierte en dos escritorios con computador, y un archivador, en armarios y cajas fuertes.
- **Huella y solidez:** son las mismas de antes, así que **las colisiones no cambian**.
- **Código:**
  - **GML** (`scr_tlc_mapa`): `tlc_mueble_unidades`, `tlc_mueble_unidades_altura` y `tlc_mueble_unidades_draw`. Hay caché en `global.ref_unid_cache`.
  - **Datos generados:** `tlc_ref_unidades(tipo)` en `scr_tlc_ref_datos`.
- **Tipos sin unidad** (cocina, taller, banco…): siguen con su módulo.

### 3. Los objetos sueltos de la 0.79 pasan a sus versiones adaptadas
- **Sustituciones** (en `generar_mapas.py`):

  | Objeto 0.79 | Versión adaptada |
  |---|---|
  | silla de oficina | cuatro variantes |
  | sillón | negro o verde |
  | papelera | papelera |
  | lámpara | lámpara |
  | mesa de centro | mesa de cristal |
  | nevera | nevera |
  | cafetera | cafetera |
  | impresora | fax |
  | TV | monitor grande |
  | máquina de escribir | máquina de escribir |
  | maceta | planta |
  | cápsula | tubo de laboratorio |

- **Islas nuevas en las salas** (`mapas/interior.py`):
  - telefonía;
  - archivo con caja fuerte;
  - sala de TV;
  - enfermería;
  - despacho;
  - cuarto de limpieza;
  - office (neveras y microondas);
  - recreo (recreativas);
  - destrozo (sillón volcado, escombros, botellas);
  - correo (buzón, carrito, máquina de escribir);
  - guardia (cama, calefactor, pecera);
  - obras (barrera, cono, extintor).
- **Reparto de las islas:** en cada planta se eligen primero las menos usadas, para que salgan todos los objetos.
- **Resultado:** el mapa usa **98 de los 104 objetos**. Los 6 restantes son recortes finos que no se ven bien: bañera, estante de pared, dos mesas de canto y dos sofás de cuero.
- **Puntos de llegada:** los que vienen de otras rooms (por ejemplo, la vuelta desde el despacho del director a P5) ya no se pueden tapar con muebles.

### 4. Suelo blanco con textura (`tools/generar_texturas.py`)
- **Dónde:** pasillos, oficinas (las moquetas azul y gris), vinilo, mármol y clínica.
- **Cómo:** son ahora **blancos con relieve**. De la textura solo se conserva la luminancia, en una gama clara (192–236), con un tinte muy leve por tipo de sala.
- **Texturas usadas:**
  - **terrazo** en oficinas y mármol;
  - **baldosa blanca con junta** en pasillos, vinilo y clínica.
- **Sin cambios:** madera, moqueta roja, chapa técnica, hormigón, asfalto y seguridad mantienen su color.

### 5. Oficina de Alan
- **Cajones del tutorial:** los tres (linterna, cuchillo y llave del archivo) van **juntos, en fila contra la pared norte, en la esquina noreste**.
  - **Separación:** 24 px, el ancho del sprite, para que no se solapen.
  - **Antes:** estaban repartidos por la sala, uno junto a la puerta.
- **Decoración nueva:**
  - **pared oeste:** armario, estante de libros y librero;
  - **reunión:** rincón con mesa de vidrio y tres sillas;
  - **segundo puesto:** computador con torre, teléfono y papelera;
  - **detalles:** trofeo, ventilador, mochila de Alan junto al escritorio, libros en el suelo, armario doble en la esquina suroeste y caja de cartón.
- **Lo que se mantiene:** el escritorio, el PC, el sofá con mesa de cristal, el sillón, la lámpara, las plantas, la cafetera y la nevera. La cafetera y la nevera se movieron a la izquierda.

## Vistas
Se generan con `tools/vista_sala.py`, sin oscuridad ni luces. **No son capturas de GameMaker.**
- **Novedad:** desde esta versión la vista dibuja también las instancias con sprite propio: escritorio, PC y cajones de Alan.
- **Archivos:**
  - `docs/SALA_oficina_alan.png`;
  - `docs/SALA_rm_p5.png`, `docs/SALA_rm_p4.png` y `docs/SALA_rm_p3.png`;
  - `docs/REFERENCIAS_ADAPTADAS.png`, con los 104 objetos y los coches.

## Archivos (sobre la 0.80)
- **Tools:**
  - `adaptar_referencias.py`: 104 objetos, lienzo de 96 × 64 y `UNIDADES`;
  - `generar_texturas.py`: `BLANCOS`;
  - `generar_mapas.py`: `ADAPTADOS`, `VARIANTES` y los puntos de llegada reservados;
  - `mapas/interior.py`: 12 islas nuevas y reparto por uso;
  - `mapas/p5.py`: la oficina de Alan;
  - `vista_sala.py`: unidades e instancias;
  - `test_muebles.cjs`: un caso nuevo y los de la 0.79 y la 0.80 al día.
- **Sprites regenerados:** `spr_tlc_ref` (104 fotogramas, 96 × 64, origen (0, 64)), `spr_tlc_auto` y `spr_tlc_suelo`.
- **Generados:** `scr_tlc_ref_datos`, `scr_tlc_texturas_datos`, `scr_tlc_mapa_datos` y las rooms.
- **GML:** `scr_tlc_mapa` (dibujo por unidades) y la versión, en el menú y en `options_windows.yy`.
- **Diff:** `PARCHE_0_81.diff`, contra la 0.80 y sin los PNG.

## Pruebas
- **`test_mapa_v2.py`:** **0 errores.** Se alcanzan las puertas, los objetos, los cajones de Alan y las llegadas.
- **`test_muebles.cjs`:** caso nuevo de la 0.81, que ejecuta el GML real con primitivas simuladas. Comprueba que:
  - cada tipo tiene unidades;
  - las piezas no se salen de la huella del mueble y respetan la altura de fila;
  - el mapa usa al menos 60 objetos adaptados distintos de forma directa;
  - ya no quedan objetos de la 0.79;
  - los cajones de Alan no se solapan.
- **`run_validation.py`** (en una copia temporal): **39 de 39 suites.**

## Qué comprobar en GameMaker
1. **Suelo blanco:** que no deslumbre con la linterna ni con la oscuridad de cada sala. Si conviene más gris, se cambia en una línea, en la gama 192–236 de `generar_texturas.py`.
2. **Muebles por unidades:** que las mesas, archivadores y sofás se vean como objetos sueltos dentro de su hueco y que Alan choque igual que antes.
3. **Oficina de Alan:** que los tres cajones se abran desde abajo, en fila, y que el tutorial los señale bien.
4. **Rendimiento:** el dibujo por unidades busca en una lista pequeña y cacheada, pero conviene mirar los fotogramas en P3 (biblioteca) y P1.
5. **Lo que no guste:** dime qué objeto o sala no te convence y lo ajusto.

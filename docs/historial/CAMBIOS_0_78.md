# Entrega Claude 0.78 — Decoración: muebles nuevos, salas llenas, puertas, cajones y cajas fuertes

- **Base:** 0.77 (mapa v3), sin probar. Incluye de la 0.75 a la 0.77 y va sobre la 0.73 probada.
- **Versión entregada:** 0.78, en `entregas/claude_0_78/work/TheLastCompiler2D.yyp`.
- **Fecha:** 4 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Problemas reportados y causa
> «la decoración está muy pobre, hay pocos objetos, poca ambientación, los que están están mal hechos, cortados a la mitad, hay objetos invisibles»

- **Mal hechos y cortados:** cada mueble era **un único sprite de 64 × 48 estirado** al tamaño de su hueco.
  - Una estantería de 1 × 9 baldosas quedaba aplastada en una franja.
  - Una planta de 1 × 1, diminuta.
  - Un archivador de 6 × 1, comprimido hasta no reconocerse.
- **Pocos objetos:** las salas solo tenían los muebles puestos a mano, unos 450 en todo el edificio, y las paredes quedaban vacías.
- **Puertas:** había un solo sprite gris para los tres tipos, y **desaparecían al abrirse**: al cruzar quedaba un hueco sin marco.

## Qué cambia
1. **Muebles por módulos (`tools/generar_muebles.py` → `spr_tlc_mueble`):**
   - **20 tipos** dibujados en pixel art en piezas de 16 × 16 que se repiten sin deformarse: esquinas, bordes y centro (como un 9-slice), y piezas para filas, columnas y sueltas.
     - Los tipos: escritorio, mostrador, archivador, rack, banco de laboratorio, consola, mesa de comedor, cocina, taquillas, banco, estantería, cajas, banco de taller, muro de cámaras, camilla, cápsula, mesa de reuniones, sofá, planta y fuente de agua.
   - **Aspecto:** vista cenital 3/4, con la cara frontal más oscura, contorno y sombra.
   - **Accesorios encima** (`spr_tlc_accesorio`, 16 objetos): monitores (algunos rotos), teclados, papeles (algunos con sangre), tazas, teléfonos, lámparas, portátiles, carpetas, bandejas, microscopios, frascos, herramientas, huellas de manos ensangrentadas y botellas.
     - Se colocan de forma determinista según el tipo de mueble.
     - Nunca en la cara frontal.
2. **Salas llenas (`tools/mapas/amueblar.py`):** contra las paredes de cada sala se añaden los muebles que tendría una oficina real, según el tipo de suelo.
   - **Qué se añade:** archivadores y estanterías en las oficinas, racks en las salas técnicas, cajas en el hormigón, bancos en el mármol y plantas en las esquinas.
   - **Qué se respeta:** puertas, vanos, objetos, elementos, enemigos, inicio y expedientes de fase 2.
   - **Resultado:** de unos 450 a **844 muebles** en total.
   - El validador comprueba que todo siga siendo alcanzable.
3. **Más ambientación de terror** (`tools/mapas/decoracion.py`):
   - **Más densidad:** el doble de manchas, papeles y objetos por sala.
   - **Escenas recolocadas en el mapa v3 y escenas nuevas:**
     - P5: la antesala de dirección, el vestíbulo de ascensores, el estudio web y la sala de videoconferencia;
     - P4: la sala de operaciones (el técnico que no llegó a la sala segura) y las baterías quemadas;
     - P3: el mirador, la sala de lectura y la sala de juntas;
     - P2: la sala de espera desbordada, la virología y la sala de rayos del fantasma;
     - P1: las exposiciones y la sucursal bancaria;
     - sótano: frente a los ascensores.
4. **Puertas nuevas** (`spr_tlc_puerta_normal`, `_electronica` y `_llave`):
   - **Normal:** de madera con paneles.
   - **Electrónica:** de acero con visores, teclado lateral (**luz roja** con el cerrojo, **verde** sin él) y franja de seguridad.
   - **Con llave:** madera con placa del símbolo y pasador.
   - **Abiertas:** se ve el marco y la hoja recogida, en lugar de desaparecer.
   - La colisión no cambia: se sigue usando la máscara del sprite provisional.
5. **Archivadores con botín y cajas fuertes que se hackean:**
   - **Contenido** en el formato `"cajon:item:n"` (archivador) o `"caja:item:n"` (caja fuerte, sprite nuevo `spr_tlc_caja_fuerte`).
   - **Hackeo:** piden un reto del banco, filtrado por tu semestre.
   - **Al abrir:** el objeto pasa a la mochila. Si no hay sitio, se queda dentro y te avisa.
   - **Reparto (11 en total):**
     - una caja fuerte y un archivador por piso;
     - una caja fuerte con munición de AK en el trastero del sótano;
     - la caja fuerte de P1 está en la sucursal bancaria.
   - La caja fuerte usa la misma caja de colisión que el archivador del tutorial.

**Objetos invisibles:** no encontré ningún mueble sólido sin dibujo; todos los tipos tienen dibujo propio o el genérico. Lo más probable es que se refirieran a los muebles deformados o a las puertas abiertas que desaparecían, y las dos cosas están corregidas. **Si en GameMaker ves alguno, dime la sala y la posición.**

## Vistas
- `docs/MUEBLES_078.png`: catálogo de muebles, puertas (con sus tres estados), caja fuerte y accesorios.
- `docs/SALA_rm_p5.png` y `docs/SALA_rm_p2.png`: salas compuestas con el mismo algoritmo que el juego (`tools/vista_sala.py`). No llevan oscuridad ni luces y no son capturas de GameMaker.

## Archivos (sobre la 0.77)
- **Tools:**
  - nuevos: `generar_muebles.py`, `mapas/amueblar.py`, `vista_sala.py` y `test_muebles.cjs`;
  - `generar_mapas.py`: llama a `amueblar` una vez por piso, al importar;
  - `mapas/decoracion.py`: escenas y densidad;
  - `mapas/p1.py` a `p5.py` y `sotano.py`: los contenedores.
- **Sprites nuevos (6):** `spr_tlc_mueble` (320 módulos), `spr_tlc_accesorio`, `spr_tlc_puerta_normal`, `spr_tlc_puerta_electronica`, `spr_tlc_puerta_llave` y `spr_tlc_caja_fuerte`. Los 36 provisionales no se tocan.
- **Generados:** `scr_tlc_muebles_datos` y `scr_tlc_mapa_datos`.
- **GML:**
  - `scr_tlc_mapa`: `tlc_mueble_modular`, que sustituye el estirado en los 20 tipos;
  - `scr_tlc_estado`: puertas con sprite por tipo, `tlc_puerta_imagen` y estados;
  - `scr_generar_hackeo`: `tlc_botin`;
  - `obj_cajon_llave` (Create y Step): botín y caja fuerte;
  - `scr_tlc_interaccion`: textos de la caja fuerte;
  - la versión, en el menú y en `options_windows.yy`.
- **Diff:** `PARCHE_0_78.diff`, contra la 0.77 y sin los PNG.

## Pruebas
- `test_mapa_v2.py`: **0 errores**, con los 844 muebles y los 11 contenedores.
- `run_validation.py` en una copia temporal: **39 de 39 suites**. La nueva, `test_muebles.cjs`, comprueba:
  - las bases de los tipos;
  - el 9-slice de 6 × 3;
  - fila, columna y pieza suelta (la estantería de 1 × 9);
  - la sombra y los accesorios deterministas solo en la tapa;
  - el formato del botín;
  - la integración de puertas y cajas fuertes.

## Qué comprobar en GameMaker
1. **Muebles:**
   - recorre P5 a P1: ninguno estirado ni aplastado, y los accesorios sobre las mesas;
   - no deberían bloquear el paso; si alguno lo hace, dime la sala.
2. **Puertas:**
   - las electrónicas, en rojo con el cerrojo y en verde tras el hackeo;
   - abiertas, se ve el marco y Alan se ve al cruzar.
3. **Caja fuerte** (por ejemplo, la de la antesala 520 de P5):
   - E abre el hackeo;
   - al resolverlo, se abre y da la munición;
   - con la mochila llena, avisa y conserva el botín.
4. **Rendimiento:** P5 y P1 con todos los muebles y la decoración, sin bajadas de fotogramas.

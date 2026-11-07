# Entrega Claude 0.83 — Notas estilo Resident Evil: documentos con soporte, páginas y un diario que se degrada

- **Base:** 0.82, sin probar. Va sobre la 0.81, que el usuario probó el 5 de noviembre de 2026. Incluye la 0.82.
- **Versión entregada:** 0.83, en `entregas/claude_0_83/work/TheLastCompiler2D.yyp`.
- **Fecha:** 5 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Petición (hoja de ruta acordada)
> Notas estilo RE.

## Qué cambia

### 1. Cada nota se lee sobre su soporte, a pantalla completa
- **Antes:** el texto aparecía plano sobre un panel oscuro.
- **Ahora:** la pantalla se oscurece y el documento aparece dibujado en pixel art, con el título arriba subrayado en rojo.
- **Los 12 soportes** (`tools/generar_documentos.py` → `spr_tlc_documento`):

  | Soporte | Aspecto | Notas que lo usan |
  |---|---|---|
  | **hoja** | papel con pliegues, esquina doblada y cerco de café | registros, protocolos, planos |
  | **cuaderno** | renglones, margen rojo y espiral | profesores, Leo, la agenda, los repasos de hackeos |
  | **post-it** | amarillo, con cinta adhesiva | nota del parabrisas, los post-its del maniquí, la clave del jefe |
  | **ficha de personal** | foto, clip y cabecera | credencial de Leo, fichas de RR. HH. |
  | **pantalla** | monitor con líneas de barrido, letras verdes y cursor parpadeante | NOC, tickets, PC del administrador, microfilm, alarma del congelador |
  | **placa metálica** | tornillos, óxido y letras grabadas | el Primer Compilador, montacargas, ruta de servicio |
  | **transcripción de grabadora** | casete encima de la hoja | grabaciones, entrevista |
  | **móvil** | pantalla de teléfono | mensajes de Sofía y de Leo |
  | **pizarra** | verde, con marco de madera y polvo de tiza; letra a mano | pizarras y kanban |
  | **diario** | tapas de cuero, cinta marcapáginas y letra a mano | vigilante, director, Tomás |
  | **expediente** | carpeta con el sello rojo CONFIDENCIAL | contratos, informes, radiografía, expedientes secretos |
  | **examen** | sin soporte, solo una franja oscura | lo que Alan observa: puertas, lucernario, rampa |

- **Letra a mano:** en cuadernos, post-its, pizarras y diarios los renglones salen algo torcidos.
- **Sangre:** algunas notas llevan manchas encima, en los márgenes, sin tapar los renglones.
- **Fecha y firma:** cada nota puede llevar fecha arriba y firma abajo (`tlc_doc_meta`). Por ejemplo, «Hoy, 15:42» en el móvil de Sofía o «- R. Castaño, vigilante nocturno».
- **Páginas:** el texto largo se reparte en páginas.
  - **A / D** o las flechas pasan página.
  - **ENTER** pasa página y, en la última, cierra.
  - **ESC** cierra.
  - El pie muestra «página 1 / 2».
- **Sonidos nuevos:** coger un papel, pasar página y el pitido de pantallas y móviles. Salen de `generar_sonidos_extra.py`, que conserva el formato del `.yyp`.

### 2. ARCHIVOS y el diario usan los mismos documentos
- **Inventario > ARCHIVOS:**
  - el documento seleccionado se ve sobre su soporte;
  - izquierda y derecha pasan página;
  - los repasos de hackeos salen como apuntes de Alan en el cuaderno.
- **J > NOTAS:** ENTER abre la nota a pantalla completa y, al cerrarla, se vuelve al diario.

### 3. El diario de Tomás, técnico de I+D
Son cuatro entradas nuevas, una por planta mientras Alan baja. Cuentan lo que ninguna otra nota contaba:
- **Qué fue el simulacro de las 11:** el director ordenó abrir la ventilación de P2 sin filtros, «siete minutos y ya».
- **Cómo se contagió Leo,** que pasaba por el pasillo con dos cafés.

Encaja con lo que ya decían la nota de Leo («me duele la cabeza desde el simulacro de las 11») y la ficha de RR. HH.

| Entrada | Lugar | Fecha | Contenido |
|---|---|---|---|
| 1 | P4, vestuarios técnicos 409 | 2 de noviembre | Primer día en el proyecto R.P.D.; el tejido se mueve hacia la mano |
| 2 | P3, copistería 311 | 3 de noviembre | La muestra 17 rompe su contenedor y Martínez se corta. «Me pica la muñeca.» |
| 3 | P2, laboratorio de virología 208 | 4 de noviembre | El simulacro y la ventilación sin filtros. Hambre. Mancha de sangre. |
| 4 | P2, unidad de cuarentena 215 | 5 de noviembre, 11:40 | **Letra degradada:** todo en minúsculas y frases sueltas, sin firma. Muy manchada de sangre. |

Las cuatro entradas aparecen en ARCHIVOS y en J > NOTAS.

## Archivos (sobre la 0.82)
- **Nuevos:**
  - `tools/generar_documentos.py`, que genera `spr_tlc_documento` (14 fotogramas: 12 soportes y 2 manchas) y `scr_tlc_documentos_datos`;
  - `work/scripts/scr_tlc_documento` (a mano): ajuste de líneas, páginas, dibujo, entrada y panel;
  - `tools/generar_sonidos_extra.py` (de la 0.74, ahora con papel, página y pitido), que genera `snd_tlc_papel`, `snd_tlc_pagina` y `snd_tlc_pitido`;
  - `tools/test_documentos.cjs`.
- **GML:**
  - `scr_tlc_hud`: panel «nota», entrada y ARCHIVOS;
  - `scr_tlc_diario`: clave del documento, textos de Tomás, lista de notas y ENTER en NOTAS;
  - `scr_tlc_fase2`: expedientes secretos;
  - `scr_tlc_supervivencia`: estado inicial;
  - `obj_tlc_elemento/Step_0`: abrir el documento;
  - la versión, en el menú y en `options_windows.yy`.
- **Mapas:** `tools/mapas/p4.py`, `p3.py` y `p2.py` (entradas del diario). Se regeneraron `scr_tlc_mapa_datos` y las rooms.
- **Pruebas al día:** `test_audio_headers.py` y `test_audio_assets.py` (19 sonidos; regeneran los nuevos en la copia temporal) y `test_fase2.cjs`.
- **Diff:** `PARCHE_0_83.diff`, contra la 0.82 y sin los PNG ni los WAV.

## Pruebas
- **`test_documentos.cjs`:** 8 casos sobre el GML real, con primitivas simuladas. Comprueba:
  - los soportes y sus áreas;
  - que cada nota tiene soporte y texto ASCII;
  - el ajuste de líneas: ancho, saltos, sangrías y que no se pierda ninguna palabra;
  - fecha y firma, y que ninguna nota pasa de 4 páginas;
  - las teclas de página y el cierre (también la vuelta al diario);
  - el dibujo dentro del área;
  - el diario de Tomás en P4, P3 y P2;
  - la integración y el registro en el `.yyp`.
- **`test_mapa_v2.py`:** **0 errores.**
- **`run_validation.py`** (en una copia temporal): **40 de 40 suites.**
- **Vistas:**
  - `docs/DOCUMENTOS_RE.png`: los soportes;
  - `docs/DOCUMENTOS_EJEMPLO.png`: seis notas reales en pantalla.

  La vista de ejemplo usa Arial para imitar la fuente por defecto de GameMaker, así que el corte de líneas puede variar un poco en el juego. No son capturas de GameMaker.

## Qué comprobar en GameMaker
1. **Una nota cualquiera:** pulsa E sobre ella. Debe aparecer el soporte con el título, el pie y el sonido. Prueba A/D o las flechas, ENTER y ESC.
2. **Lectura:** si el texto queda pequeño o grande en algún soporte, dímelo; se cambia en una línea de `SOPORTES`.
3. **Inventario > ARCHIVOS:** el documento se ve a la derecha y las flechas laterales pasan página.
4. **J > NOTAS:** ENTER abre la nota y ESC vuelve al diario.
5. **El diario de Tomás:** vestuarios de P4, copistería de P3, virología y cuarentena de P2.

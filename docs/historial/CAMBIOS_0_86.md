# Entrega Claude 0.86 — Ambientación de instalación invadida: baldosa verdosa, muros 3/4, vegetación y luz verde azulada

- **Base:** 0.85, **probada por el usuario en GameMaker** («ya probé las anteriores y está bien», 7 de noviembre de 2026). Incluye de la 0.82 a la 0.85.
- **Versión entregada:** 0.86, en `entregas/claude_0_86/work/TheLastCompiler2D.yyp`.
- **Fecha:** 7 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Petición
> Encontré una imagen que me gustó mucho; quisiera que te basaras en ella para la ambientación y el diseño de las habitaciones. ¿Podrías convertir todo mi juego en algo así?

## Qué tomamos de la referencia (y qué no)
La imagen es solo **referencia de estilo**: no se copia nada de ella. Todo el pixel art de esta versión es propio y está generado por `tools/generar_ambiente.py`.
- **Del estilo tomamos:**
  - suelo de baldosa clara verde menta con juntas y grietas;
  - muros con la parte superior clara y una **cara frontal** con grietas y hiedra (vista 3/4);
  - **matas de vegetación** invadiendo el suelo;
  - **círculo de luz** alrededor del personaje sobre una **oscuridad verde azulada**;
  - todo el color tirando a verde.
- **En la historia,** la vegetación es el tejido del Proyecto R.P.D. Nace en los laboratorios de P2 y se extiende por el edificio:
  - P2 es la planta más invadida, seguida de P1, el sótano, P3, P4 y, por último, P5;
  - en las salas seguras apenas crece;
  - no aparece en la oficina de Alan, donde empieza el juego.

## Qué cambia

### Suelo
Ocho tipos de suelo pasan a ser **baldosas verde menta** dibujadas a mano, cada una con junta, bisel, grano y una variante gastada con musgo en las juntas:
- pasillos;
- las oficinas (moquetas azul y gris);
- vinilo;
- mármol (en ajedrez);
- clínica (más clara);
- baños (baldosa pequeña);
- seguridad.

Madera, moqueta roja, chapa técnica, hormigón y asfalto conservan su textura, con el tono verdoso nuevo.

### Muros en vista 3/4
- **Parte superior** clara y gris verdosa, con un filo oscuro.
- **Cara frontal** (`spr_tlc_cara`, 10 variantes) en cada baldosa de muro con suelo justo debajo:
  - lisa, con junta o zócalo;
  - agrietada;
  - con humedad;
  - desconchada;
  - con hiedra colgando (más cuanto más invadida está la planta).
- **Decoración de pared:** ventanas, cuadros, relojes y sangre siguen encima de la cara.

### Vegetación (`spr_tlc_veg`, 16 piezas)
- **Matas** de 32 px agrupadas en focos, matojos, musgo y hojas secas.
- **Grietas del suelo** sueltas, ahora como piezas aparte para que no se repitan.
- **Sin colisión:** se dibuja sobre el suelo y debajo de los muebles.

### Luz y color
- **Oscuridad** verde azulada en lugar de negra.
- **Círculo de luz tenue** alrededor de Alan, de unos 70 px, además de la linterna. Se ve el suelo cercano aunque la linterna apunte a otro lado; no cambia lo que detectan los enemigos.
- **Gradación verdosa** de todo el escenario, por multiplicación, antes de la oscuridad. El HUD no se tiñe.
- **Objetos adaptados:** los 104 objetos de tus paquetes se regeneraron con el tinte verde azulado (antes, azul).

## Archivos (sobre la 0.85)
- **Nuevos:**
  - `tools/generar_ambiente.py` (baldosas, parte superior y cara de los muros, vegetación y la vista `docs/AMBIENTE.png`);
  - `tools/mapas/vegetacion.py` (dónde van las caras y la vegetación, y el crecimiento por planta);
  - `tools/test_ambiente.cjs`;
  - los sprites `spr_tlc_cara` y `spr_tlc_veg`.
- **Tools:**
  - `generar_texturas.py`: usa las baldosas y muros nuevos;
  - `adaptar_referencias.py`: tinte verde azulado;
  - `generar_mapas.py`: datos `caras` y `veg`;
  - `vista_sala.py`: dibuja todo esto y simula la luz del juego (argumentos 7 y 8: x, y del círculo);
  - `test_fase2.cjs`: simulaciones nuevas.
- **GML:**
  - `scr_tlc_mapa`: vegetación, parte superior de los muros sin oscurecer, y sus caras;
  - `obj_tlc_luz/Draw_64`: oscuridad verdosa, círculo de luz y gradación;
  - la versión, en el menú y en `options_windows.yy`.
- **Regenerados:** `spr_tlc_suelo`, `spr_tlc_muro`, `spr_tlc_ref`, `spr_tlc_auto`, `scr_tlc_mapa_datos` y las rooms.
- **Diff:** `PARCHE_0_86.diff`, contra la 0.85 y sin los PNG ni los WAV.

## Pruebas
- **`test_ambiente.cjs`:** 5 casos. Comprueban:
  - los sprites y sus fotogramas;
  - las caras y la vegetación de cada planta;
  - que P2 está mucho más invadida que P5 y que las salas seguras casi no lo están;
  - el orden de dibujo;
  - la luz.
- **`test_mapa_v2.py`:** **0 errores.**
- **`run_validation.py`** (en una copia temporal): **42 de 42 suites.**
- **Vistas:** `vista_sala.py` imita la luz del juego, pero **no son capturas de GameMaker**:
  - `docs/AMBIENTE_P2_LUZ.png` y `docs/AMBIENTE_P5_LUZ.png`, con luz;
  - `docs/SALA_rm_p2.png`, `docs/SALA_rm_p5.png` y `docs/SALA_oficina_alan.png`, sin oscuridad;
  - `docs/AMBIENTE.png`, con las piezas.

## Qué comprobar en GameMaker
1. **El tono:** que la gradación verdosa y la oscuridad no dejen el juego demasiado oscuro ni demasiado verde. Se ajustan en `obj_tlc_luz/Draw_64`: el color de multiplicación (196, 228, 214) y el de la oscuridad (2, 12, 12).
2. **El círculo de luz:** que se note sin restar miedo; si es mucho, se reduce de 72 px.
3. **Los muros:** que las caras casen con las puertas y las esquinas.
4. **Rendimiento:** la vegetación y las caras se recorren cada fotograma con un filtro de vista. Conviene mirar los fotogramas en P2, la planta más invadida.
5. **Lo que no te guste,** dímelo: la cantidad de vegetación por planta se cambia en `CRECIMIENTO` (`tools/mapas/vegetacion.py`).

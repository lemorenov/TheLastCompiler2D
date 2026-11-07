# Entrega Claude 0.67 — Decoración y ambientación con sprites nuevos

- **Base:** 0.66 (en `entregas/claude_0_66/`, sin probar). La 0.67 incluye de la 0.62 a la 0.66.
- **Versión entregada:** 0.67, en `entregas/claude_0_67/work/TheLastCompiler2D.yyp`.
- **Fecha:** 3 de noviembre de 2026 · **Agente:** Claude.
- **Punto de la visión del usuario:** 2 (decoración de terror, sangre y empresa).
- **GameMaker:** **no ejecutado.**

## Sprite nuevo: `spr_tlc_deco` (38 fotogramas de 48 × 48)
Pixel art generado por código con `tools/generar_decoracion.py`. La hoja con todos los fotogramas está en `docs/DECORACION.png`. **Los 36 sprites de personajes no se tocan.**

| Tipo | Fotogramas |
|---|---|
| Sangre | charco grande y pequeño, salpicadura, arrastre, huellas, huella de mano |
| Oficina | papeles, papeles con sangre, folletos de LabGit, silla volcada, monitor roto, CPU, teclado con café derramado, caja de archivos, maletín, planta muerta |
| Edificio | cristales, charco de agua, señal de piso mojado, carrito de limpieza, dispensador de agua volcado, extintor, bolsa de basura, escombros del techo, cables sueltos, quemadura |
| Médico (P2) | vendas, jeringas y pastillas, contenedor de residuos biológicos, traje de protección, camilla manchada, bolsa de cadáver |
| Escenas | cadáver cubierto con una sábana, barricada de tablones, casquillos |
| Parqueadero | mancha de aceite, marcas de neumático, cono |

**Reproducible:** las imágenes y los identificadores son deterministas, así que volver a generar no cambia nada. Para añadir fotogramas se agregan al final del catálogo, sin reordenar.

## Cómo se reparte (`tools/mapas/decoracion.py`)
1. **Reglas por tipo de suelo:**

   | Suelo | Decoración |
   |---|---|
   | Oficinas (moqueta) | sillas volcadas, monitores, papeles y algo de sangre |
   | Baños y cocinas | charcos, cristales, señales de piso mojado |
   | Salas técnicas | cables, CPU, quemaduras |
   | Zonas médicas | vendas, jeringas, residuos, camillas |
   | Parqueadero | aceite, neumáticos, conos |
   | Pasillos | rastros de sangre en su dirección, huellas, folletos |

   La cantidad depende del tamaño de la sala.
2. **Escenas colocadas a mano** (64 en total), que cuentan lo que pasó:
   - **P5:** alguien fue arrastrado hacia los baños, hay un compañero cubierto en el open plan, huellas que llevan a la escalera de servicio y el maletín de Leo.
   - **P4:** los baños inundados y un rack quemado en el centro de datos.
   - **P3:** archivos por el suelo y el maletín del profesor Valencia con la evidencia.
   - **P2:** la cuarentena con bolsas de cadáver alineadas y trajes de protección, y las camillas de la enfermería.
   - **P1:** la barricada rota del vestíbulo, casquillos junto a recepción, los cristales de la fachada, un cadáver y el comedor de la horda.
   - **Sótano y despacho del director:** también tienen sus escenas.
3. **Lo que se respeta:**
   - La decoración **nunca bloquea** (no tiene colisión).
   - **Nunca tapa** muros, muebles sólidos, puertas, objetos interactivos ni el punto de entrada.
   - Las **salas seguras no tienen sangre**: se sienten a salvo.
   - La **oficina de Alan tampoco tiene sangre**: el comienzo es tranquilo.
   - Lo que hay en una sala secreta **solo se dibuja al descubrirla**.
4. **Brillo de equipos:** los servidores, las cámaras, las consolas y la recreativa dan un brillo azul tenue (una luz `pantalla` por sala). Usa el sistema de luces de la 0.65.

Cada piso tiene entre 100 y 200 decorados.

## Cómo funciona en GML
- El generador escribe en cada sala un campo `deco` con: x, y, fotograma, ángulo, escala, capa y sala secreta.
- `tlc_mapa_deco()`, en `scr_tlc_mapa`, dibuja con `draw_sprite_ext(spr_tlc_deco, …)` solo lo que está en cámara:
  - la **capa 0** (suelo), bajo los muebles;
  - la **capa 1** (objetos), encima.
- El decorado aleatorio antiguo (`tlc_mapa_decorado`) queda solo para salas sin datos de decoración.

## Ajustar a tu gusto
- **Densidad o tipos por suelo:** `REGLAS` y la fórmula de cantidad en `decoracion.py`.
- **Tamaño de cada objeto:** `ESCALA`.
- **Escenas:** `ESCENAS`, en baldosas. Si una posición cae sobre un mueble, se mueve a la baldosa libre más cercana.
- **Salas sin sangre:** `SIN_SANGRE`.
- **Después de cambiar algo:**

  ```bash
  python tools/generar_mapas.py
  ```
- **Vista previa aproximada de una sala:**

  ```bash
  python tools/vista_decoracion.py rm_p5
  ```

  Genera `docs/VISTA_rm_p5.png`. No es una captura de GameMaker: no tiene oscuridad ni luces.

## Archivos (sobre la 0.66)
- **Juego:**
  - nuevo: `sprites/spr_tlc_deco/` (con su registro en el `.yyp`);
  - modificados:
    - `scr_tlc_mapa` (`tlc_mapa_deco` y las dos capas);
    - `scr_tlc_mapa_datos` (generado);
    - versión en el menú y en `options_windows.yy`.
- **Tools:**
  - nuevos: `generar_decoracion.py`, `mapas/decoracion.py`, `vista_decoracion.py` y `test_decoracion.py` (registrado en `run_validation.py`);
  - modificados: `generar_mapas.py` y `test_jefes.cjs` (el sótano tiene además el brillo de pantallas).
- **Documentos:** `docs/DECORACION.png` y `docs/VISTA_rm_p1.png`, `VISTA_rm_p2.png` y `VISTA_rm_p5.png`.
- **Diff:** `PARCHE_0_67.diff`, sin los PNG.

## Pruebas
- `run_validation.py`: **33 de 33 suites** (las 32 de antes más `test_decoracion`).
- **`test_decoracion`:**
  - el sprite está registrado y es de 48 × 48;
  - cada PNG coincide exactamente con lo que dibuja el generador;
  - cada fotograma tiene su escala;
  - en las 11 salas del mapa v2, la decoración nunca cae sobre sólidos ni sobre objetos interactivos;
  - los datos son válidos;
  - la colocación es determinista;
  - las salas seguras y la oficina de Alan no tienen sangre;
  - lo de las salas secretas queda oculto;
  - hay una cantidad mínima por piso.
- **`validate_project`:** comprueba las dimensiones de los fotogramas, las capas y las referencias del sprite nuevo.
- **Límite:** **no hay prueba en el motor.** El aspecto final, con la oscuridad, la linterna y las luces, solo se puede juzgar en GameMaker.

## Qué comprobar en GameMaker
1. Que el proyecto abre sin avisos sobre `spr_tlc_deco` y que el sprite se ve en el editor con sus 38 fotogramas.
2. **Recorrido por P5:**
   - la oficina de Alan, con papeles y sin sangre;
   - el open plan, con el arrastre hacia los baños y el compañero cubierto;
   - la cocina, con cristales y el dispensador volcado.
3. **P2, cuarentena:** las tres bolsas de cadáver y los trajes. **P1, vestíbulo:** la barricada rota y los cristales de la fachada.
4. Que con la linterna la decoración se ve bien y no tapa nada importante.
5. **Si algo resulta excesivo o escaso:** dime en qué sala y lo ajusto en `decoracion.py`.

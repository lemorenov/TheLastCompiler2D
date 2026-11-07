# Entrega Claude 0.65 — Arenas de jefe: el despacho del director y el parqueadero de Leo

- **Base:** 0.64 (en `entregas/claude_0_64/`, sin probar). La 0.65 incluye la 0.62, la 0.63 y la 0.64.
- **Versión entregada:** 0.65, en `entregas/claude_0_65/work/TheLastCompiler2D.yyp`.
- **Fecha:** 3 de noviembre de 2026 · **Agente:** Claude.
- **Punto de la visión del usuario:** 6 (ambientación de arena para los jefes).
- **GameMaker:** **no ejecutado.**

## 1. Despacho privado del director (Germán Augusto Osorio)
El despacho era una sala antigua de 640 × 352 con bloques sueltos y suelo genérico. Ahora es una **sala del mapa v2**, como los pisos, con su suelo, sus muebles, su oscuridad y sus luces. Se define en `tools/mapas/direccion.py`.

- **Distribución:**
  - **Recibidor del ascensor privado:** puertas de latón. Por aquí se llega desde la dirección general 521 de P5 y por aquí se vuelve.
  - **Archivo privado:** expedientes, la caja fuerte forzada, la pistola y la munición.
  - **Despacho:**
    - un **ventanal** con la ciudad a oscuras bajo la lluvia;
    - el **escritorio** de nogal con su lámpara verde, el monitor y una mancha de sangre;
    - el sillón;
    - su **retrato rasgado**;
    - la vitrina de trofeos;
    - una **maqueta de la torre** con el atrio del monumento latiendo en rojo;
    - la biblioteca;
    - cristales rotos y una alfombra;
    - el **muro de cámaras** desde el que vigilaba el edificio.
- **Cobertura:** cuatro **columnas** permiten esquivar su embestida.
- **Luces:**
  - la lámpara del escritorio, de luz cálida;
  - las pantallas, azules y con parpadeo;
  - el piloto del ascensor;
  - **relámpagos** que iluminan el despacho por el ventanal.
- **Al empezar el combate:**
  - Aparece la **presentación del jefe**: «GERMÁN AUGUSTO OSORIO / Director general de LabGit», en grande durante 2,6 segundos, como en los survival horror.
  - Suena el aviso de jefe y la barra de salud lleva su nombre.
  - Se enciende la **luz roja de emergencia** y todo el encuadre late en rojo.
  - Los **relámpagos** son mucho más frecuentes.
  - El **ascensor se bloquea**: no hay salida hasta que uno de los dos caiga. El panel previo ahora lo advierte («ESC - Prepararte» sigue disponible).
- **Al derrotarlo:** el ambiente de combate termina y el ascensor vuelve a funcionar.
- **Compatibilidad con partidas guardadas:**
  - el director sigue apareciendo en (480, 96);
  - la figura Momo 10 sigue en (560, 288);
  - las dos posiciones están sobre suelo libre en el nuevo despacho.

## 2. La arena de Leo (parqueadero B del sótano)
- **Junto a la plaza 17 está el auto de Alan**, con los faros encendidos y las **luces de emergencia intermitentes**. Prepara la escena de las llaves del auto (cinemáticas, punto 7).
- **Ambientación:**
  - tres **bidones ardiendo**, con llamas animadas y luz de fuego;
  - una **baliza roja giratoria**;
  - el **rastro de sangre** de Leo;
  - cinta amarilla de cuarentena.
- **Al empezar el combate:**
  - Aparece la presentación «LEO / Tu mejor amigo. Ya no te reconoce.» y la barra común.
  - **Apagón:** los fluorescentes del parqueadero B se apagan. Solo quedan el fuego, los faros, los intermitentes y la baliza, que gira más rápido.
  - Se suman la luz roja de emergencia y el pulso rojo.
- **Retirada:** se mantiene como estaba. Puedes subir a prepararte y, al volver, Leo recupera su salud.

## 3. Fuentes de luz con color (sistema nuevo, reutilizable)
- **Cómo se declaran:** cada sala del mapa puede declarar `luces`, con posición, radio y tipo. Los tipos son:
  - `calida`;
  - `pantalla`;
  - `fuego`;
  - `faro`;
  - `intermitente`;
  - `baliza`;
  - `relampago`;
  - `emergencia` (solo durante un combate).
- **Cómo funcionan en GML:**
  - **Oscuridad:** dentro de la *surface* de oscuridad, cada fuente resta un halo con cuatro elipses concéntricas. Es el mismo método que la linterna y los fluorescentes de la 0.62.
  - **Color:** después de dibujar la oscuridad, `tlc_mapa_resplandor()` añade el color de cada fuente con mezcla aditiva (`bm_add`) y degradado (`draw_circle_colour`). Es lo que da el naranja del fuego o el azul de las pantallas.
  - **Intensidad:** la calcula `tlc_luz_fuente()` según el tipo y el tiempo.
- **Uso futuro:** servirá para el pase de decoración (punto 2) en todos los pisos.

## Archivos (sobre la 0.64)
- **Juego:**
  - `rooms/rm_direccion/rm_direccion.yy`: regenerado. La versión antigua queda en la 0.64.
  - Scripts:
    - `scr_tlc_mapa` (luces, color, apagón y 13 muebles nuevos);
    - `scr_tlc_hud` (presentación y barra común de jefe);
    - `scr_tlc_mapa_datos` (generado);
    - `scr_tlc_mundo` (el despacho ya no crea sus objetos por código);
    - `scr_tlc_diario` (ruta del despacho).
  - Objetos:
    - `obj_tlc_luz/Draw_64` (tinte de color);
    - `obj_tlc_elemento/Step_0` (ascensor sellado);
    - `obj_gestor_partida/Other_4` (aviso al entrar) y `Draw_64` (versión);
    - `options_windows.yy`.
- **Tools:**
  - nuevos: `mapas/direccion.py` y `test_jefes.cjs`;
  - modificados:
    - `generar_mapas.py` (campo `luces`, validado);
    - `mapas/p5.py` (nueva llegada al despacho);
    - `mapas/sotano.py` (arena de Leo);
    - `mapa_mocks.cjs`;
    - `test_visual.cjs`: el despacho sale de la lista de salas antiguas.
- **Diff:** `PARCHE_0_65.diff`.

## Pruebas
- `run_validation.py`: **31 de 31 suites** (las 30 de antes más `test_jefes`).
- **`test_jefes` (9 casos):**
  - el despacho es sala del mapa v2 colgada de P5, con sus muebles y cuatro columnas;
  - las posiciones del director y del Momo 10 son compatibles;
  - la ida y la vuelta entre P5 y el despacho llegan a suelo libre;
  - las luces son de tipos conocidos;
  - sin combate no hay jefe ni luz de emergencia; con el director en pie sí, y al derrotarlo termina;
  - durante el combate hay más del doble de relámpagos;
  - el apagón del parqueadero B ocurre solo durante el combate con Leo;
  - los intermitentes alternan;
  - hay presentación del jefe y el ascensor queda sellado.
- **`test_mapa_v2`:** el despacho y el parqueadero son alcanzables, y sus elementos están sobre suelo libre.
- **Límite:** **no hay prueba visual.** El aspecto de las luces, el color y la presentación solo se puede juzgar en GameMaker.

## Qué comprobar en GameMaker
1. Con la llave del archivo y la tarjeta, entra al despacho desde la 521 de P5. Debe verse el recibidor con el ascensor de latón y, al fondo, la lámpara del escritorio y las pantallas.
2. Mira el ventanal: lluvia, edificios y algún relámpago que ilumina la sala.
3. Activa el encuentro con ENTER:
   - presentación con su nombre;
   - luz roja que late;
   - relámpagos frecuentes;
   - si intentas salir, aviso de ascensor bloqueado.
4. Usa las columnas para esquivar la embestida. Al vencerlo, el ascensor vuelve a funcionar y el AK sigue disponible.
5. En el sótano, el parqueadero B: el auto de Alan con intermitentes junto a la plaza 17, el fuego de los bidones y la baliza.
6. Habla con Leo: presentación «LEO», apagón de los fluorescentes y pelea con el fuego, los faros y la linterna.
7. **Ajuste por gusto:**
   - Si la luz te parece demasiado oscura o demasiado clara, el radio y el tipo de cada fuente están en `tools/mapas/direccion.py` y `sotano.py`. Después de cambiarlos hay que ejecutar `python tools/generar_mapas.py`.
   - El tinte de color se ajusta con el `0.32` de `tlc_mapa_resplandor`.

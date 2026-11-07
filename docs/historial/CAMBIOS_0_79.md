# Entrega Claude 0.79 — Ambiente de terror con las referencias del usuario: objetos, paredes, salas amuebladas y la oficina de Alan

- **Base:** 0.78 (decoración), sin probar. Incluye de la 0.75 a la 0.78 y va sobre la 0.73 probada.
- **Versión entregada:** 0.79, en `entregas/claude_0_79/work/TheLastCompiler2D.yyp`.
- **Fecha:** 4 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Petición
> «te conecté a una carpeta llamada Objetos, ahí te dejé muchos ejemplos, diseños e ideas de objetos y escenarios… haz un ambiente digno de un juego de terror… decora bien absolutamente todas las habitaciones… la oficina de Alan también muy bien decorada»

## Sobre las referencias (`C:\Users\Leonardo\Desktop\Objetos`, 25 imágenes)
- **Qué hay:** tilesets de oficina, laboratorio y hospital; máquinas expendedoras; basura y escombros; puertas de varios estilos; salas oscuras con estanterías; sangre en paredes y suelos; muebles de casa; coches; consolas; y emotes de Resident Evil.
- **Por qué no se copian:** muchas son **paquetes de otros autores**, con firma (@LuisLudic, Celianna) o de tiendas y RPG Maker. Copiar sus píxeles en el juego infringiría sus derechos, así que **ningún píxel se copió**.
- **Cómo se usaron:** como guía de **qué objetos hacen falta** y de **la paleta**: azules fríos, metal sucio, madera oscura y sangre. Todo se dibujó desde cero con los generadores del proyecto.
- **Si alguno es un paquete con licencia que compraste,** se puede importar aparte en GameMaker y sustituir los dibujos.

## Qué cambia
1. **26 objetos sueltos nuevos** (`tools/generar_objetos.py` → `spr_tlc_objeto`):
   - **Oficina:** silla de oficina, papelera, impresora, lámpara de pie, perchero, sillón, mesa baja, nevera pequeña, cafetera, televisor y máquina de escribir.
   - **Comedor y vestíbulo:** expendedoras de refresco y de snacks.
   - **Hospital y laboratorio:** gotero, biombo y tubo de espécimen.
   - **Basura y parqueadero:** contenedor, cubo, bolsas, barriles, palés, neumáticos, barrera de hormigón y cajas de madera.
   - **Otros:** maceta grande y la **mesa auxiliar de Alan**.
   - Cada objeto ocupa exactamente su hueco y no sobresale (no queda cortado por los muros).
2. **Decoración de pared** (`spr_tlc_pared`, 16 piezas; `tools/mapas/paredes.py`):
   - **Qué hay:** ventanas con lluvia en la fachada, cuadros (uno torcido), relojes, pizarras con código, corchos con notas, rejillas, extintores, señales de salida y de riesgo biológico, persianas rotas, apliques, grietas, sangre chorreando y manos ensangrentadas.
   - **Dónde:** sobre la cara de los muros de **todas las salas y pasillos**, según el tipo de sala. Nunca encima de puertas ni vanos.
   - **Sangre:** fuera de la oficina de Alan, una de cada cuatro paredes puede llevarla.
3. **Interior amueblado en todas las habitaciones** (`tools/mapas/interior.py`). Además de los muebles contra las paredes de la 0.78, en el centro de cada sala se colocan conjuntos completos según el tipo:
   - **Oficinas:** puestos de trabajo (escritorio, silla y papelera) y reuniones.
   - **Salas de espera:** sillones con mesa baja.
   - **Salas técnicas:** filas de racks.
   - **Clínicas:** camilla con gotero y bancos de laboratorio con tubo de espécimen.
   - **Almacenes:** cajas, palés y barriles.
   - **Garantía de recorrido:** un conjunto solo se acepta si ninguna baldosa que antes se alcanzaba queda aislada, y cada sala varía sus conjuntos.
   - **Total:** de 844 a **1213 muebles y objetos**.
4. **La oficina de Alan, decorada a mano:**
   - estantería de libros, cafetera y nevera pequeña;
   - alfombra, sofá con mesa baja y sillón;
   - lámpara de pie, perchero, papelera y dos plantas, una de ellas grande;
   - **su mesa auxiliar**, con el portátil, la **foto de Sofía** y una **figura del tanque de Battle City**;
   - en la pared, pizarra con código, reloj y ventanas.
   - Respeta su escritorio, el PC, los tres cajones del tutorial y el punto de inicio.
5. **Escenas a mano:**
   - expendedoras en la cocina de P5 y en la sala de espera de P2;
   - contenedores, barriles, neumáticos y palés en el parqueadero A del sótano.

## Vistas
- `docs/OBJETOS_079.png`: catálogo de objetos y de piezas de pared.
- `docs/SALA_oficina_alan.png`: la oficina de Alan, el despacho de Leo y la cocina.
- `docs/SALA_rm_p5.png`, `docs/SALA_rm_p1.png`, `docs/SALA_rm_p2.png` y `docs/SALA_rm_p4.png`: zonas de cada piso.

Las vistas se generan con `tools/vista_sala.py`, sin oscuridad ni luces, y no son capturas de GameMaker. No muestran las piezas que dibuja el código del juego (monumento, columnas, escaleras, alfombras, cubículos) ni los objetos con sprite propio (escritorio de Alan, cajones).

## Archivos (sobre la 0.78)
- **Tools:**
  - nuevos: `generar_objetos.py`, `mapas/paredes.py` y `mapas/interior.py`;
  - `generar_mapas.py`: interior y capa de pared;
  - `mapas/amueblar.py`: excluye la 501, que está hecha a mano;
  - `mapas/p5.py`, `p2.py` y `sotano.py`: oficina de Alan y objetos a mano;
  - `vista_sala.py`: dibuja objetos y pared;
  - `test_muebles.cjs`: caso nuevo.
- **Sprites nuevos:** `spr_tlc_objeto` (26) y `spr_tlc_pared` (16). Ningún sprite existente cambia.
- **Generados:** `scr_tlc_objetos_datos` y `scr_tlc_mapa_datos`.
- **GML:**
  - `scr_tlc_mapa`: objetos sueltos en `tlc_mapa_mueble` y la capa de pared después de los muros;
  - la versión, en el menú y en `options_windows.yy`.
- **Diff:** `PARCHE_0_79.diff`, contra la 0.78 y sin los PNG.

## Pruebas
- `test_mapa_v2.py`: **0 errores**, con los 1213 muebles. Se siguen alcanzando todas las zonas, elementos, cajones y llegadas.
- `run_validation.py` en una copia temporal: **39 de 39 suites**.

## Qué comprobar en GameMaker
1. **Oficina de Alan:** que se vea bien, que los tres cajones y el PC sigan siendo usables y que la puerta electrónica quede libre.
2. **Todas las salas:** que ningún mueble ni objeto tape el paso a una puerta o a un objeto. Si alguno lo hace, dime la sala.
3. **Paredes:** ventanas, cuadros y señales sobre los muros, ninguno flotando en el suelo.
4. **Rendimiento:** P1 y P5 tienen muchos objetos; comprobar que no bajan los fotogramas.

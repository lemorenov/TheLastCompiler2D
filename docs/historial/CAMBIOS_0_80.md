# Entrega Claude 0.80 — Los paquetes del usuario adaptados a nuestro estilo: suelos y muros con textura, objetos con volumen y coches

- **Base:** 0.79, sin probar. Incluye de la 0.75 a la 0.79 y va sobre la 0.73 probada.
- **Versión entregada:** 0.80, en `entregas/claude_0_80/work/TheLastCompiler2D.yyp`.
- **Fecha:** 5 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Petición
> «todos los compré, además de que no quiero que los metas tal cual, cámbiales cosas para que sea a nuestro estilo, que se sigue viendo muy plano y quiero que tengan más detalles»

## Licencia
El usuario compró los paquetes de `C:\Users\Leonardo\Desktop\Objetos`. Se usan como **material de partida**, siempre transformado, nunca tal cual.
- **Conviene revisar la licencia de cada paquete:** que permita modificarlos y usarlos en un juego distribuido. Lo habitual es que sí, pero depende del vendedor.
- **Las láminas originales no se copian al proyecto.** Solo quedan los sprites ya adaptados, y las herramientas leen las láminas de esa carpeta.

## Cómo se adaptan (`tools/adaptar_referencias.py`)
1. **Recorte** de la pieza y **quitado del fondo** por distancia al color de fondo de la lámina; se quitan restos y flechas.
2. **Reescalado a nuestra rejilla:** 16 px por baldosa. Cada objeto ocupa su hueco más una baldosa de altura (vista 3/4).
3. **Paleta reducida** a 12 colores y **gradación de terror:** menos saturación, más oscuro y un tinte frío azulado.
4. **Contorno oscuro de 1 px**, como el resto de nuestros sprites.
5. **Desgaste:** suciedad en uno de cada 18 píxeles y, en algunos, salpicaduras de sangre.

## Qué cambia
1. **36 objetos adaptados** (`spr_tlc_ref`), con volumen:
   - **Basura:** contenedores, cubos, bolsas, montones de basura, cajas rotas, escombros, botellas y neumático.
   - **Almacén:** palé, cajas de plástico, de madera y de cartón, y barriles oxidados y azules.
   - **Calle y parqueadero:** sillón destrozado, carrito, cono y barreras.
   - **Máquinas:** cinco expendedoras, una fuente de agua y un botiquín mural.
   - **Oficina:** extintor, lámpara, dos plantas, ordenador, impresora y acuario.
2. **Siete coches vistos desde arriba** (`spr_tlc_auto`) para todos los coches verticales del parqueadero.
3. **Suelos con textura** (`tools/generar_texturas.py` → `spr_tlc_suelo`):
   - **15 tipos de suelo,** antes de color plano: moqueta, tablones, baldosas, mármol, chapa técnica, hormigón, asfalto, adoquín, clínico, losas del pasillo…
   - **Variantes:** dos por tipo, una de ellas reflejada y más sucia, para que no se note la repetición.
   - **Tinte por sala:** moqueta azul, gris o roja según la sala.
4. **Muros con textura** de piedra y ladrillo (`spr_tlc_muro`), oscurecida para que el suelo destaque, con el filo superior iluminado y la sombra de abajo.
5. **Volumen real:**
   - Los objetos adaptados y los coches miden una baldosa más que su hueco y se dibujan **después de los muros**: lo que está contra la pared la tapa por abajo, como en una vista 3/4.
   - Su sombra va en la base.
6. **El mapa los usa:**
   - **Sustitución automática:** las plantas y fuentes de una baldosa pasan a las versiones adaptadas, y lo mismo los barriles, bolsas, neumáticos, palés, cajas, cubos y contenedores de la 0.79.
   - **Islas nuevas:** puesto informático (ordenador, impresora y silla), basura, chatarra, acuario y almacén, según el tipo de sala.
   - **Rincones de máquinas:** en la cocina de P5, en el vestíbulo de P1 y en la sala de espera de P2.
   - **Parqueadero A del sótano:** contenedores, barriles, montón de basura, neumático, palé, conos y una barrera en la rampa.
   - **El sótano no tiene ventanas** en la fachada.

## Vistas
Todas se generan con `tools/vista_sala.py`, sin oscuridad ni luces; no son capturas de GameMaker.
- `docs/REFERENCIAS_ADAPTADAS.png`: los 36 objetos y los coches, ya adaptados.
- `docs/SALA_rm_p5.png`, `docs/SALA_oficina_alan.png`, `docs/SALA_rm_p1.png` y `docs/SALA_rm_sotano.png`.

## Archivos (sobre la 0.79)
- **Tools:**
  - nuevos: `adaptar_referencias.py` y `generar_texturas.py`;
  - `generar_mapas.py`: sustitución por las versiones adaptadas;
  - `mapas/interior.py`: islas nuevas;
  - `mapas/p1.py`, `p2.py`, `p5.py` y `sotano.py`: máquinas y basura;
  - `mapas/paredes.py`: sin ventanas en el sótano;
  - `vista_sala.py`: texturas, objetos altos y coches;
  - `test_muebles.cjs`: caso nuevo.
- **Sprites nuevos:** `spr_tlc_ref` (36), `spr_tlc_auto` (7), `spr_tlc_suelo` (30) y `spr_tlc_muro` (2).
- **Generados:** `scr_tlc_ref_datos`, `scr_tlc_texturas_datos` y `scr_tlc_mapa_datos`.
- **GML (`scr_tlc_mapa`):**
  - suelo con `draw_sprite_part` de la textura;
  - muro con textura;
  - `tlc_mueble_alto` y `tlc_mueble_alto_draw` (objetos altos y coches después de los muros);
  - la versión, en el menú y en `options_windows.yy`.
- **Diff:** `PARCHE_0_80.diff`, contra la 0.79 y sin los PNG.

## Pruebas
- `test_mapa_v2.py`: **0 errores**. La solidez y la huella de cada objeto no cambian.
- `run_validation.py` en una copia temporal: **39 de 39 suites**.

## Qué comprobar en GameMaker
1. **Suelos y muros:** que las texturas se vean y casen en los bordes de cada sala.
2. **Objetos altos contra la pared norte:** que la tapen por abajo y no queden cortados. Alan pasa por delante de ellos.
3. **Parqueadero:** los coches nuevos y que la colisión siga igual.
4. **Rendimiento:** suelos y muros se dibujan por bloques de 32 px; comprobar los fotogramas en P1 y P5.
5. **Lo que no termine de gustar:** dime qué objeto o textura y lo ajusto en `adaptar_referencias.py` o en `generar_texturas.py`.

# Entrega Claude 0.82 — Jefes por cinemática: sin círculo amarillo ni «Enfrentarlo»

- **Base:** 0.81, **probada por el usuario en GameMaker el 5 de noviembre de 2026** («ya las probé y están bien»). Incluye de la 0.75 a la 0.81.
- **Versión entregada:** 0.82, en `entregas/claude_0_82/work/TheLastCompiler2D.yyp`.
- **Fecha:** 5 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Petición (hoja de ruta acordada)
> Jefes: nada de círculo amarillo con «Enfrentarse»; al llegar a un punto, cinemática y combate automático.

## Antes y ahora
- **Antes:**
  1. Alan pulsaba E sobre un círculo amarillo: «Llamar a Leo» o «Inspeccionar el despacho».
  2. La primera vez salía la cinemática.
  3. Después aparecía un panel con «ENTER - Enfrentarlo | ESC - Prepararte».
- **Ahora:**
  1. **Aviso previo.** Al acercarse al jefe, con línea de visión, sale un aviso que deja retirarse para prepararse:
     - Leo, a unos 440 px: «Entre las columnas, alguien arrastra los pies. Es Leo. Si te acercas más, te verá.»
     - Director, a unos 320 px: «El director está de espaldas, frente a las cámaras. Si te acercas, no habrá vuelta atrás.»
  2. **Cinemática sola.** Si Alan sigue avanzando (radio de 260 px para Leo y de 190 px para el director), empieza sin pulsar nada:
     - **la primera vez,** la escena completa de la 0.68;
     - **en los reintentos** (tras morir o salir de la sala), una escena corta de dos líneas con el jefe ya transformado.
  3. **Combate directo.** Al terminar la escena, o al omitirla con TAB, empieza el combate: presentación del jefe con nombre y barra, el sonido del jefe y un aviso con la clave del combate (línea roja de Leo o círculo violeta del director). Como antes, la salida del despacho queda bloqueada.
- **Sin rastro del sistema anterior:** no queda el círculo amarillo, ni el texto «E» sobre el disparador, ni los paneles «leo» y «director» con ENTER/ESC.

## Ajustes para que nada obligue a pelear
- **Nota del director:** el memorando (`dir_nota`), necesario para la caja fuerte secreta del archivo, estaba sobre el escritorio, a 91 px del director. Ahora está en el **recibidor** (120, 248), así que se puede leer sin empezar el combate.
- **Comprobado con las posiciones del mapa:**
  - **Sótano:** ningún objeto queda dentro del radio de Leo.
  - **Despacho:** dentro del radio del director solo queda la reserva AK, que es su recompensa.
- **Mensaje del carro sin vencer a Leo:** ahora dice «Leo sigue entre las columnas, al oeste. Acércate y resuelve el encuentro».

## Archivos (sobre la 0.81)
- **`scr_tlc_cine`:**
  - escenas `leo_reintento` y `director_reintento` (campo `base`: desde qué momento de la escena larga se dibuja);
  - `tlc_cine_fin` empieza el combate cuando el destino es `combate_leo` o `combate_director`;
  - funciones nuevas `tlc_jefe_radio` y `tlc_jefe_disparador_step`.
- **`obj_tlc_elemento`:**
  - Step: los tipos `director` y `encuentro` llaman al disparador y ya no responden a E;
  - Draw: sin círculo amarillo.
- **`scr_tlc_interaccion`:** el disparador no se ofrece como objetivo de E.
- **`scr_tlc_hud`:** fuera los paneles «leo» y «director» (entrada y dibujo).
- **`scr_tlc_mundo`:** texto del carro.
- **`tools/mapas/direccion.py`:** posición del memorando. Se regeneraron `scr_tlc_mapa_datos` y las rooms.
- **Pruebas:** `test_cine.cjs` (un caso nuevo y dos al día) y `test_jefes.cjs` (al día).
- **Versión:** 0.82, en el menú y en `options_windows.yy`.
- **Diff:** `PARCHE_0_82.diff`, contra la 0.81.

## Pruebas
- **`test_cine.cjs`,** con el GML real y primitivas simuladas. Comprueba que:
  - lejos no pasa nada, y cerca sale un único aviso;
  - tras un muro no empieza;
  - dentro del radio empieza la cinemática, y al terminar o al pulsar TAB, el combate, sin panel;
  - durante el combate no se repite;
  - el reintento usa la escena corta;
  - con el jefe derrotado no hace nada;
  - el director da su aviso violeta.
- **`test_mapa_v2.py`:** **0 errores.**
- **`run_validation.py`** (en una copia temporal): **39 de 39 suites.**

## Qué comprobar en GameMaker
1. **Leo:** entra al parqueadero B desde la garita S4 y camina hacia el oeste. Primero debe salir el aviso; al acercarte, la cinemática; al terminar, el combate con su barra.
2. **Reintento de Leo:** muere o sube a P1 y vuelve. Debe salir la escena corta, no la completa.
3. **Director:**
   - recorre el recibidor y el archivo (pistola, caja fuerte con la nota leída) sin que empiece el combate;
   - al acercarte al escritorio, cinemática y combate, con la salida bloqueada.
4. **Radios:** si se sienten demasiado grandes o pequeños, dime y los cambio. Están en `tlc_jefe_radio`.

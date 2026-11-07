# Entrega Claude 0.74 — Armas a una y dos manos, puños y Alan de espaldas

- **Base:** 0.73, probada por el usuario en GameMaker el 4 de noviembre de 2026 («todo funciona bien»). Incluye de la 0.68 a la 0.72.
- **Versión entregada:** 0.74, en `entregas/claude_0_74/work/TheLastCompiler2D.yyp`.
- **Fecha:** 4 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Cambios pedidos
1. **Puños.** Sin arma, Alan pelea con los puños.
   - **Partida nueva:** empieza con los puños hasta que encuentra el cuchillo. Antes no podía atacar.
   - **Selección:** tecla **0**, o **Q**, que ahora recorre puños → cuchillo → pistola → … → AK.
   - **Postura:** con los puños, Alan levanta la guardia mirando al cursor. Cada golpe estira un brazo, alternando el izquierdo y el derecho.
   - **Combate:**
     - alcance de 20 px (el cuchillo llega a 27);
     - daño de 8 (el cuchillo hace 22);
     - aturden 30 pasos (el cuchillo, 18), lo que da tiempo para huir;
     - un golpe cada 24 pasos;
     - ruido muy bajo: radio de 36 (el cuchillo, 60).
   - **Sonido nuevo:** `snd_tlc_golpe`.
2. **Cuchillo más pequeño y en una mano.** El sprite se dibuja al 40 % (antes, al 65 %).
3. **Pistola y Magnum en una mano**, con el brazo extendido. De frente y de espaldas, el otro brazo cuelga junto al cuerpo; de lado lo tapa el torso.
4. **Escopeta, MP5 y AK a dos manos**, como antes.

## El fallo de Alan de espaldas
- **Causa probable:** la dirección del apuntado se medía desde los **pies** de Alan, que son el origen del sprite. Con el cursor sobre su cuerpo, o a la altura del pecho, el juego lo contaba como «arriba» y Alan quedaba de espaldas. Además, el orden de dibujo de los brazos usaba otra referencia (y − 10), así que las dos cosas no coincidían.
- **Corrección:**
  - el apuntado se mide desde el **pecho** (y − 12);
  - hay una **zona muerta de 12 px**: con el cursor encima de Alan no gira;
  - los brazos van detrás del cuerpo solo cuando Alan mira hacia arriba.
- **Cómo comprobarlo:** con el cursor a un lado, a la altura del cuerpo, Alan mira de lado; con el cursor abajo, mira de frente.

## Vista previa
`docs/ARMAS_074.png` muestra las poses de los trajes original y R.P.D. con cada arma (y el golpe) en las cuatro direcciones.
- **Cómo se genera:** `tools/vista_armas.py` la dibuja a partir del GML real, con un dibujo aproximado hecho con Pillow. No es una captura de GameMaker.
- **Corrección que salió de la vista previa:** de frente, los brazos de la guardia se cruzaban en X. Ahora cada puño sale de su hombro.

## Audio: un detalle importante
`tools/generate_audio.py` es de una versión anterior. Si se ejecuta sobre el proyecto, reescribe el `.yyp` y los `.yy` de todos los sonidos en otro formato. En esta entrega lo ejecuté, lo detecté y restauré los archivos.
- **Los sonidos nuevos se generan con `tools/generar_sonidos_extra.py`**: el WAV se crea por código y el `.yy` se copia del de `snd_tlc_cuchillo`, en el formato de GameMaker 2024.
- **`generate_audio.py` lleva ahora un aviso** en la primera línea. Solo lo usa la prueba de cabeceras, en una copia temporal.

## Archivos (sobre la 0.73)
- **GML:**
  - `scr_tlc_fase2`:
    - funciones nuevas `tlc_aim_pivot_y`, `tlc_arma_agarre`, `tlc_alan2_colores`, `tlc_puno_avance`, `tlc_alan2_punos` y `tlc_alan2_puno`;
    - cambian `tlc_aim_update`, `tlc_f2_weapon`, `tlc_f2_alan_draw`, `tlc_alan2_armado_visible`, `tlc_alan2_brazos` y `tlc_armed_tip`;
    - texto de ayuda de los puños.
  - `scr_tlc_supervivencia`:
    - `arma:"punos"` y `punos:true` en la partida nueva;
    - el golpe en `tlc_combate`;
    - la tecla 0;
    - los puños en el ciclo de Q, en el HUD y en el nombre del objeto.
  - `scr_tlc_hud`: nombre «PUÑOS» en el inventario.
  - `scr_tlc_guardado`:
    - `"punos"` es un arma válida;
    - las partidas anteriores reciben `punos:true` al cargar.
  - `scr_tlc_diario`: ayuda de controles («0: puños»).
  - La versión, en el menú y en `options_windows.yy`.
- **Recursos:** sonido nuevo `snd_tlc_golpe`, registrado en el `.yyp`. **Ningún sprite cambia:** los puños son brazos dibujados por el juego, como los de las armas.
- **Tools:** `generar_sonidos_extra.py` (nuevo), `vista_armas.cjs` y `vista_armas.py` (nuevos) y el aviso en `generate_audio.py`.
- **Pruebas:**
  - **Nuevas:**
    - `test_alan2.cjs`: apuntado desde el pecho y zona muerta, cuerpo de frente aunque el cursor quede algo por encima, tamaños y agarres, brazo libre colgando, y guardia y golpe de los puños;
    - `test_arsenal.cjs`: partida nueva con puños, daño, aturdimiento, ruido, sonido, alcance y alternancia de manos.
  - **Ajustadas:**
    - `test_escopeta`, `test_domain` y `test_arsenal`: ciclo de Q con los puños;
    - `test_audio_*`: 17 sonidos;
    - harnesses `rig_harness` y `f2_harness`: funciones nuevas.
- **Diff:** `PARCHE_0_74.diff`, sin PNG ni WAV.

## Pruebas
`run_validation.py` en una copia temporal: **37 de 37 suites.** Son pruebas del GML con funciones de GameMaker simuladas; no sustituyen ejecutar el juego.

## Qué comprobar en GameMaker
1. **Partida nueva:** al pulsar clic antes de tener el cuchillo, Alan da puñetazos, se oye el golpe y los infectados quedan aturdidos.
2. **Orientación:** con cualquier arma, mueve el cursor alrededor de Alan.
   - **Debe:** mirar hacia el cursor; de espaldas solo cuando apuntas arriba.
   - **Con el cursor encima de Alan:** no debe girar.
3. **Agarres:**
   - el cuchillo se ve más pequeño y en una mano;
   - la pistola y la Magnum, en una mano;
   - la escopeta, la MP5 y la AK, a dos manos.
4. **Teclas:** 0 selecciona los puños y Q recorre todas las armas.
5. **Partidas guardadas:** carga una partida de la 0.73; debe cargar normalmente y permitir pulsar 0.
6. **Traje clásico** (Extras > V): los puños no tienen dibujo propio, pero el golpe funciona.

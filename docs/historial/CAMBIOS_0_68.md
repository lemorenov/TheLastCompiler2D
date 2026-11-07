# Entrega Claude 0.68 — Cinemáticas: las llaves del carro, las cámaras, el director y Leo

- **Base:** 0.67, probada por el usuario («todo funciona») y **promovida a base**. La 0.61 está en `respaldos/base_0_61/`.
- **Versión entregada:** 0.68, en `entregas/claude_0_68/work/TheLastCompiler2D.yyp`.
- **Fecha:** 3 de noviembre de 2026 · **Agente:** Claude.
- **Punto de la visión del usuario:** 7.
- **GameMaker:** **no ejecutado.**

## La historia que se cuenta ahora
1. **Lobby, 07:43** (prólogo jugable). Tres líneas nuevas en el diálogo:
   - **Leo** le pide prestado el carro: el suyo está en el taller y al mediodía tiene que llevarle las medicinas a su mamá.
   - **Alan** le da las llaves: «Nivel menos uno, plaza diecisiete».
   - **Leo** promete cuidarlo.
2. **P4, NOC: cinemática de cámaras.** La primera vez que miras las cámaras se ve en blanco y negro la **CÁMARA 17 del sótano**, a las 15:52. La escena tiene líneas de barrido, ruido, «REC» y la hora en pantalla:
   - Leo está junto al carro de Alan, con las llaves.
   - Tose sangre y cae de rodillas.
   - **Convulsiona** en el suelo.
   - Se levanta **transformado**, mira a la cámara y llega «SIN SEÑAL».
   - Después se abre la nota de las cámaras, como antes.
3. **Despacho del director:**
   - **Antes del combate:** Germán Augusto Osorio está de espaldas, frente al muro de cámaras. Le recuerda a Alan que lo contrató recién graduado y le confiesa que el proyecto de I+D fue su apuesta y que firmó cada permiso y apagó cada alarma. Alan le ruega que salga con él. El director le pide que no dude si lo ve cruzar la puerta y se vuelve con los ojos rojos. Después sale la elección de siempre: ENTER para enfrentarlo, ESC para prepararte.
   - **Al derrotarlo:** recupera un instante la lucidez y le dice dónde está el arma. Alan se lamenta: «Usted me dio mi primera oportunidad, don Germán… Lo siento de verdad». En las cámaras, alguien espera en la plaza 17.
4. **Sótano, plaza 17:**
   - **Antes del combate:** Leo, apoyado en el carro de Alan, le dice que no se acerque, que quería llevar el carro a la salida para ir por ayuda y que no puede soltar las llaves. Alan le recuerda el café que le debe. Leo alcanza a decir «Corre…».
   - **Al derrotarlo:** en un último momento de lucidez, Leo le devuelve las llaves y le pide que le diga a Sofía que el café lo paga él.
   - **Lo que deja al caer:**
     - **Las llaves de tu carro.** Ahora **hacen falta para irse**: sin ellas, el carro no arranca.
     - **La credencial de Leo**, que es **la recompensa**:
       - un documento en ARCHIVOS con la foto del primer día y la nota «Socio, el de mañana lo pagas tú»;
       - un **cuarto extra permanente**, «Recuerdo de Leo», en el menú de Extras (ahora 4).
   - Si no recoges las cosas de Leo, siguen donde cayó al volver al sótano.
5. **Epílogo:** si llevas la credencial, Alan se la enseña a Sofía: «me devolvió las llaves… y me dejó esto». Sofía responde: «Entonces lo vamos a recordar así, sonriendo».

## Mejoras visuales del prólogo y del epílogo
- **Personajes:** Alan, Sofía y Leo aparecen con **sus sprites** (antes eran rectángulos). En el epílogo, Alan y Sofía están juntos.
- **El viaje en carro, desde dentro:**
  - parabrisas con lluvia y limpiaparabrisas;
  - carretera que avanza y edificios que pasan;
  - tablero con volante y radio («98.4 FM NOTICIAS»).
- **Sirenas:** luces de sirena con la ambulancia del prólogo y durante la huida del epílogo.

## Cómo funciona (para aprender GameMaker)
- **Motor:** `scr_tlc_cine` (script nuevo) es un motor de cinemáticas genérico.
  - `tlc_cine_iniciar(id, panel_siguiente)` pone `global.panel = "cine"`. Con eso **el mundo se detiene** (lo hace `tlc_simulacion`), porque el panel ya no está vacío.
  - `tlc_cine_step` avanza el texto: ENTER o ESPACIO para seguir, TAB para omitir.
  - `tlc_cine_draw` dibuja la escena con los sprites reales (`draw_sprite_ext`, rotados en las caídas), las franjas de cine y el texto.
- **Al terminar:**
  - se guarda la llave `cine_<id>`, así que cada cinemática se ve una sola vez por partida;
  - se abre el panel siguiente (la elección de combate o la nota de las cámaras).
- **Para añadir una cinemática:** un `case` en `tlc_cine_datos` (con sus líneas) y, si hace falta, una escena en `tlc_cine_draw`.
- **Índices del lobby:** ya no están fijados a mano (antes 10, 13 y 14). `tlc_prologo_rango(p, "lobby")` los calcula, así que se pueden añadir líneas sin romper nada.

## Archivos (sobre la base 0.67)
- **Juego:**
  - nuevo: `scr_tlc_cine` (y su registro en el `.yyp`);
  - modificados:
    - `scr_tlc_prologo` (líneas de las llaves, rangos, sprites, interior del carro y epílogo con la credencial);
    - `scr_tlc_lobby` (rangos y nota de Leo);
    - `scr_tlc_hud` (panel `cine`, paneles de elección y objetos clave);
    - `scr_tlc_mundo` (recompensa de Leo, credencial y llaves para el carro);
    - `scr_tlc_perfil` (extra `leo`);
    - `scr_tlc_titulo` (cuatro extras);
    - `scr_tlc_diario` (documento de la credencial y objetivo final);
    - `scr_tlc_fase2`, `scr_tlc_supervivencia` y `scr_tlc_visual` (nombres, pistas e iconos);
    - `obj_tlc_elemento/Step_0` (disparadores);
    - `obj_leo_jefe/Step_0` y `obj_director/Step_0` (cinemáticas finales);
    - versión.
- **Tools:**
  - nuevo: `test_cine.cjs`;
  - actualizados por cambios intencionales:
    - `test_prologo.cjs` (24 líneas; el lobby tiene 7);
    - `test_mapa_runtime.cjs`, `test_fase1a.cjs` y `test_titulo.cjs` (4 extras);
    - `test_director.cjs` y `test_leo.cjs` (simulacros de las funciones nuevas);
    - `test_profesores.cjs` (lista de objetos clave).
- **Diff:** `PARCHE_0_68.diff`, sobre la base 0.67.

## Pruebas
- `run_validation.py`: **34 de 34 suites** (las 33 de antes más `test_cine`).
- **`test_cine` (10 casos):**
  - las cinco cinemáticas existen, con texto ASCII y voces conocidas;
  - ENTER completa la línea y avanza, y al terminar abre la elección sin repetirse;
  - TAB omite la escena;
  - los disparadores están conectados: director, Leo, NOC, y las muertes de Leo y del director;
  - Leo suelta las llaves y la credencial donde cae, y siguen allí al volver;
  - la credencial da el documento y el extra permanente, sin guardar el perfil dos veces;
  - el carro no arranca sin las llaves;
  - las líneas de las llaves están en el lobby;
  - el epílogo cambia solo si llevas la credencial;
  - el script está registrado y los extras son 4.
- **Partidas guardadas:**
  - Siguen cargando: el perfil acepta el campo nuevo y rechaza valores que no sean booleanos.
  - Si Leo ya había caído en una partida antigua, sus llaves aparecen al entrar al sótano.
- **Límite:** **no hay prueba visual.** La composición de cada escena solo se puede juzgar en GameMaker.

## Qué comprobar en GameMaker
1. **Prólogo:** la casa con los sprites de Alan y Sofía y el viaje visto desde dentro del carro (lluvia, limpiaparabrisas, radio y la sirena de la ambulancia). En el lobby, habla con Leo y comprueba las tres líneas de las llaves.
2. **P4, NOC:** usa las cámaras (cerca de la 401) y mira la escena completa de la cámara 17. Al terminar debe abrirse la nota de las cámaras.
3. **Despacho del director:** la escena previa, la elección de combate y, al vencerlo, la escena final.
4. **Sótano:**
   - Llama a Leo: escena, elección y combate.
   - Al vencerlo: la despedida y, en el suelo, las llaves y la credencial.
   - Intenta subir al carro sin las llaves: debe salir un aviso.
5. **Epílogo:** con la credencial, las dos líneas nuevas con Sofía. En el menú, Extras debe mostrar «4 / 4» o «… / 4» y el «Recuerdo de Leo».
6. **TAB** omite cualquier cinemática. Comprueba que después se ve la elección o la nota.

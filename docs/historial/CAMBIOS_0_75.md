# Entrega Claude 0.75 — Armas al estilo Metal Slug y Alan sin arma

- **Base:** 0.73, probada por el usuario («todo funciona bien»).
- **La 0.74 queda descartada.** Hacía de los puños un arma y el usuario aclaró que solo quería que Alan pudiera caminar sin nada en las manos. De la 0.74 solo se conserva la idea de apuntar desde el pecho, ahora reescrita.
- **Versión entregada:** 0.75, en `entregas/claude_0_75/work/TheLastCompiler2D.yyp`.
- **Fecha:** 4 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Petición
> «quiero que te bases tal cual en como lo hacen en los juegos de metal slug clasicos» + «solo quería que alan pudiera caminar sin nada en las manos».

Se imita la **forma** en que los Metal Slug clásicos sostienen y disparan las armas. Los dibujos son propios: no se copia ningún sprite de esos juegos.

## Cómo empuña Alan cada arma
- **Pose dibujada, no arma girada.** Las piernas caminan y la parte de arriba sostiene el arma con una pose dibujada en pixel art para cada dirección. Antes el arma rotaba píxel a píxel hacia el ratón.
- **Pistola:** en una mano, con el brazo extendido hacia delante a la altura del pecho. El otro brazo cuelga atrás.
- **Magnum:** a dos manos, con los brazos estirados, como un revólver pesado.
- **Escopeta, MP5 y AK:** a la cadera, con las dos manos, como la ametralladora pesada de los clásicos.
  - La mano de atrás va en la empuñadura.
  - La de delante, bajo el cañón.
  - La culata queda bajo el brazo.
- **Cuchillo:** en la mano, con la hoja hacia delante. El tajo va en dos tiempos: levanta el brazo y lo baja con una estela blanca.
- **Proporciones de los clásicos:**
  - las armas largas miden unos dos tercios de la altura de Alan (23 de 32 px);
  - la pistola, un tercio;
  - todas llevan contorno oscuro.
- **8 direcciones de apuntado:**
  - Se dibujan cinco poses: derecha, diagonal arriba, arriba, abajo y diagonal abajo. Las tres de la izquierda son su espejo, como en los clásicos.
  - Apuntando arriba, el cañón asoma por encima de la cabeza.
  - **Las balas siguen yendo exactamente hacia el ratón;** la pose redondea a la dirección más cercana.
- **Disparo:**
  - **Retroceso** de dos fotogramas: el arma salta hacia atrás y hacia arriba, y vuelve. La Magnum patea más.
  - **Fogonazo** en la boca del cañón, con el ángulo de la pose. Es mayor con la escopeta, la AK y la Magnum.
  - **Casquillos** de latón que saltan hacia atrás, caen, rebotan y desaparecen; hay como mucho 16 a la vez. El revólver no expulsa casquillos.
  - El trazo del disparo sale de la boca del cañón.

## Sin arma
- **Manos libres:** Alan empieza la partida sin arma y camina con los brazos sueltos (el sprite de caminar de siempre).
- **Tecla 0:** guarda el arma. **Q** recorre «sin arma» → cuchillo → pistola → … → AK.
- **Sin ataque:** sin arma, el clic no hace nada. No hay combate a puñetazos.
- **HUD:** muestra «SIN ARMA».
- **Partidas guardadas:** las anteriores cargan normalmente; el arma «ninguna» es válida.

## Alan de espaldas
- **Causa:** el apuntado se medía desde los pies.
- **Corrección:**
  - ahora se mide desde el pecho, con una zona muerta de 12 px;
  - hay 5° de margen entre las 8 direcciones, para que la pose no tiemble en los bordes;
  - Alan queda de espaldas **solo** cuando apuntas hacia arriba.

## Archivos (sobre la 0.73)
- **Tools:**
  - `generar_armas.py` (nuevo): plantillas de las 6 armas, rotación en pixel art, poses, fogonazo, script de datos y `docs/ARMAS_V2.png`;
  - `generar_alan.py`: `escribir()` admite tamaño y origen. Los sprites de Alan no se regeneran.
- **Sprites nuevos (19):**
  - `spr_alan2_<traje>_<arma>`, 18 en total (3 trajes × 6 armas): 30 fotogramas de 56 × 56, con el origen en los pies (28, 48);
  - `spr_tlc_fogonazo`.
  - **Ningún sprite existente cambia;** los 36 provisionales siguen intactos.
- **Script generado:** `scr_tlc_armas_datos`, con la boca del cañón y la salida de casquillos por arma y dirección.
- **GML:**
  - `scr_tlc_fase2`:
    - funciones nuevas: `tlc_aim_pivot_y`, `tlc_aim_dir8_update`, `tlc_alan2_cara`, `tlc_alan2_arma_base`, `tlc_alan2_arma_anim` y `tlc_alan2_arma_punto`;
    - cambian `tlc_aim_update`, `tlc_f2_alan_draw`, `tlc_alan2_armado_visible` y `tlc_armed_tip`;
    - `tlc_alan2_brazos` ya no se usa, pero se conserva.
  - `scr_tlc_supervivencia`:
    - «sin arma» (`ninguna`), la tecla 0 y Q;
    - `tlc_pose_disparo`, los casquillos y el fogonazo;
    - el efecto antiguo del disparo queda solo para el modo clásico.
  - `scr_tlc_hud`, `scr_tlc_guardado` y `scr_tlc_diario` (ayuda: «0: guardar el arma»).
  - `obj_alan/Create_0` (`aim_dir8`).
  - La versión, en el menú y en `options_windows.yy`.
- **Pruebas:**
  - **Nueva:** `test_armas_v2.py`, con 6 casos: estructura, sprites deterministas, poses visibles, agarres, datos y cuerpos intactos. Se añadió a `run_validation.py`.
  - **`test_alan2.cjs`:** las pruebas de las capas, el espejo, el cabeceo, la animación, las 8 direcciones, la boca del cañón y «sin arma» se reescribieron.
  - **`test_arsenal.cjs`:**
    - casos nuevos: partida sin arma, tecla 0, retroceso y casquillos;
    - ajustado: el ciclo de Q.
  - **Ajustadas:** `test_escopeta` y `test_domain`, por el ciclo de Q y el arma inicial; `rig_harness` carga las funciones nuevas.
- **Diff:** `PARCHE_0_75.diff`, contra la 0.73 y sin PNG.

## Pruebas
`run_validation.py` en una copia temporal: **38 de 38 suites.** Son pruebas del GML con funciones simuladas y de los recursos; no sustituyen ejecutar el juego.

## Vista previa
`docs/ARMAS_V2.png` muestra los trajes original y R.P.D. con las 6 armas, en reposo y disparando (con el fogonazo) o dando el tajo, en las 8 direcciones. Está compuesta con Pillow igual que la compone el juego, pero no es una captura de GameMaker.

## Qué comprobar en GameMaker
1. **Partida nueva:** Alan camina sin nada en las manos y el clic no hace nada.
2. **Al recoger el cuchillo y luego la pistola:**
   - la pose cambia;
   - con el cursor alrededor de Alan, la pose sigue al cursor en 8 direcciones;
   - Alan queda de espaldas solo al apuntar arriba;
   - la pose no tiembla en los bordes entre direcciones.
3. **Al disparar cada arma:**
   - hay retroceso y fogonazo en la boca del cañón;
   - salen casquillos que rebotan, salvo con la Magnum;
   - el trazo sale del cañón.
4. **Cuchillo:** el tajo levanta y baja el brazo con la estela.
5. **Teclas:** 0 guarda el arma y Q recorre todas las armas.
6. **Caminando con un arma:** el arma sube y baja con el torso, sin despegarse del cuerpo.
7. **Partidas guardadas:** carga una partida de la 0.73.
8. **Rendimiento:** son 18 sprites nuevos de 56 × 56. Comprueba que la carga y la memoria de texturas sean normales.

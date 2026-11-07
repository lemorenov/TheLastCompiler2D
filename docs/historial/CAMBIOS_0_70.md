# Entrega Claude 0.70 — Animación de Alan: caminar, idle, tres trajes y armas en la mano

- **Base:** 0.69 (en `entregas/claude_0_69/`, sin probar), que incluye la 0.68.
- **Versión entregada:** 0.70, en `entregas/claude_0_70/work/TheLastCompiler2D.yyp`.
- **Fecha:** 3 de noviembre de 2026 · **Agente:** Claude.
- **Punto de la visión del usuario:** 11, el último.
- **GameMaker:** **no ejecutado.**
- **Los 36 sprites provisionales no se tocan.** `validate_project` lo comprueba con su huella. Los sprites nuevos son recursos aparte y se pueden desactivar en **Extras, tecla V**.

## Qué se corrigió
Problemas de los provisionales:
- Al caminar de frente o de espaldas, los cuatro fotogramas eran casi iguales: las piernas apenas se movían.
- El idle era un solo fotograma, sin respiración. En las vistas laterales aparecía en pose de paso.
- Al caminar de lado, los brazos no se movían.
- Con un arma, esta flotaba delante del cuerpo y los brazos seguían colgando.

## Alan v2 (`tools/generar_alan.py`)
- **Identidad conservada.** La cabeza (pelo, cara y las gafas del traje elegante) se copia **píxel a píxel** del sprite provisional de cada traje y dirección. El cuerpo se dibuja con las **mismas proporciones y colores**, medidos en los provisionales.
- **Caminar:** 4 pasos reales.
  - **Contacto:** una pierna en el suelo y la otra levantada 2 px; brazos opuestos.
  - **Paso:** piernas juntas y la cabeza sube 1 px (cabeceo).
  - **De lado:** zancada de verdad, con la pierna lejana más oscura y los brazos balanceándose en sentidos opuestos.
- **Idle:** piernas juntas en todas las direcciones y **respiración**: el torso y la cabeza suben 1 px durante 0,9 s de cada 2,4 s.
- **Los tres trajes:**
  - **original:** camiseta negra con el tatuaje en el antebrazo izquierdo y zapatillas blancas;
  - **elegante:** traje gris oscuro, camisa blanca, corbata roja y manga larga;
  - **R.P.D.:** camisa azul marino, chaleco negro con la franja blanca, cinturón y botas.
- **Armas en la mano.** Un cuerpo «armado» sin brazos, al que el juego dibuja los brazos:
  - **Hombros:** salen del hombro correspondiente según hacia dónde mira Alan, que ahora es **la dirección en la que apunta**.
  - **Pistola y Magnum:** las dos manos al mango.
  - **Escopeta, MP5 y AK:** una mano en el mango y la otra en el guardamanos.
  - **Cuchillo:** un solo brazo.
  - **Mangas:** cortas (manga y luego piel) en los trajes original y R.P.D.; largas en el elegante.
  - **Al apuntar hacia arriba,** los brazos y el arma quedan detrás del cuerpo.
  - **Al recargar,** el arma gira como antes, y las manos la acompañan.
- **Cinemáticas, prólogo y menú de Extras** usan el Alan nuevo en reposo (`tlc_alan_pose`).
- **Interruptor:** **Extras, tecla V:** «Animación de Alan: NUEVA / CLÁSICA». Se guarda en el perfil y vale para todas las partidas. Con «clásica», todo se dibuja exactamente como antes.

## Cómo funciona (para aprender GameMaker)
- **Recursos:** 9 sprites `spr_alan2_<traje>_<walk|idle|armado>` de **16 fotogramas** cada uno. El fotograma es `dirección * 4 + paso` (dirección 0 abajo, 1 arriba, 2 izquierda, 3 derecha). Así, un solo sprite contiene las cuatro direcciones, en lugar de un recurso por dirección.
- **Mismo tamaño y origen** que los provisionales (24 × 32, origen 12, 31). La máscara de colisión sigue siendo la de siempre, así que el movimiento y los choques no cambian.
- **Dónde se elige el dibujo:**
  - `tlc_unarmed_draw` elige el sprite v2, el fotograma de paso o la respiración en reposo;
  - `tlc_f2_alan_draw` usa el cuerpo armado y `tlc_alan2_brazos` cuando llevas un arma en la mano;
  - las manos se calculan con **la misma fórmula** que la posición del arma (`tlc_f2_weapon`), así que siempre coinciden con ella.
- **Para ajustar el pixel art:** se edita `generar_alan.py` (paletas, `pierna_frente`, `piernas_lado`, `torso`, `brazo`) y se ejecuta:

  ```bash
  python tools/generar_alan.py
  ```

  El generador también escribe `docs/ALAN_V2.png` y tres GIF animados para revisar sin abrir GameMaker.

## Archivos (sobre la 0.69)
- **Juego:**
  - nuevos: 9 sprites `spr_alan2_*` (y su registro en el `.yyp`);
  - modificados:
    - `scr_tlc_fase2` (`tlc_alan2_*`, brazos, `tlc_alan_pose` y `tlc_unarmed_draw`);
    - `scr_tlc_cine` y `scr_tlc_prologo` (retratos);
    - `scr_tlc_perfil` (`alan_v2`);
    - `scr_tlc_titulo` (Extras: línea V y Alan de muestra);
    - `obj_gestor_partida/Step_1` (tecla V) y `Draw_64` (versión);
    - `options_windows.yy`.
- **Tools:**
  - nuevos: `generar_alan.py`, `test_alan2.cjs` y `test_alan2.py`;
  - modificados:
    - `rig_harness.cjs` (funciones nuevas y simulacros);
    - `test_provisional057.cjs`: sigue probando el modo clásico, con el interruptor en «clásica»;
    - `run_validation.py`.
- **Documentos:** `docs/ALAN_V2.png` y `docs/ALAN_V2_original.gif`, `ALAN_V2_elegante.gif` y `ALAN_V2_rpd.gif`.
- **Diff:** `PARCHE_0_70.diff`, sin los PNG.

## Pruebas
- `run_validation.py`: **37 de 37 suites** (las 35 de antes más `test_alan2.cjs` y `test_alan2.py`).
- **`test_alan2.py`:**
  - 9 sprites de 16 fotogramas, 24 × 32, con el origen de los provisionales;
  - cada PNG coincide con el generador;
  - la cabeza es idéntica a la del provisional en los tres trajes y las cuatro direcciones;
  - caminar tiene poses distintas y cabeceo;
  - el idle respira;
  - el cuerpo armado no tiene manos.
- **`test_alan2.cjs`:**
  - el sprite y el fotograma correctos para caminar y para reposar (respiración);
  - con cada arma: el cuerpo mira hacia donde apuntas, la mano llega al punto exacto del arma, un brazo con el cuchillo y dos con las armas de fuego;
  - el orden de dibujo al apuntar hacia arriba;
  - las mangas largas o cortas según el traje;
  - sin brazos armados si estás oculto o no tienes el arma;
  - los retratos y el modo clásico;
  - la integración con Extras y con el perfil.
- **`test_provisional057`:** 168 casos del modo clásico, sin cambios.
- **Límite:** **no hay prueba en el motor.** Cómo se ve la animación en movimiento y los brazos con cada arma solo se puede juzgar en GameMaker.

## Qué comprobar en GameMaker
1. Camina en las cuatro direcciones: la pierna que avanza, el cabeceo y los brazos opuestos. Quédate quieto: respiración suave.
2. Equipa cada arma (1 a 6) y apunta alrededor con el ratón.
   - Alan debe girar hacia el ratón y los brazos llegar al arma.
   - Comprueba también al recargar y al apuntar hacia arriba.
3. Cambia de traje en Extras (E): elegante y R.P.D.
4. **Extras, tecla V:** compara con la animación clásica. Si prefieres la clásica o algún detalle no te convence, dime qué y lo ajusto en el generador.

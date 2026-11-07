# Entrega Claude 0.69 — Limpieza final (M5): secretos, resumen, textos y equilibrio

- **Base:** 0.68 (en `entregas/claude_0_68/`, sin probar). Sobre la base vigente 0.67.
- **Versión entregada:** 0.69, en `entregas/claude_0_69/work/TheLastCompiler2D.yyp`.
- **Fecha:** 3 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## 1. Las 12 salas secretas existen de verdad
- **El problema:** el juego decía «Salas secretas n / 12», pero en el mapa solo había **8**, así que nunca se podía llegar al total.
- **El total ahora se calcula:** el generador de mapas escribe `tlc_mapa_secretos_lista()` y cada contador del juego usa esa lista: el inventario, el plano, el aviso al descubrir una sala y el resumen final.
- **Cuatro salas nuevas.** Cada una tiene su pista, su recompensa y un documento que amplía la historia:

  | Sala | Dónde | Pista | Contenido |
  |---|---|---|---|
  | Bóveda de cintas antiguas | P4, al fondo de la cintoteca 416 (panel de la derecha) | Nota a lápiz en el «registro de copias» | La **cinta 0001** del Primer Compilador y munición Magnum |
  | Cámara acorazada de tesorería | P3, pared sur de la tesorería 316 | La nota del profesor Valencia | El **libro de caja B**, con los pagos del director al proyecto, y un botiquín y munición |
  | Sala de rayos sellada | P2, radiología 213 (puerta plomada) | Ninguna: se descubre con la linterna | La radiografía del **paciente 0**, y munición de MP5 y vendas |
  | Caja fuerte del director | Despacho, archivo privado | El memorando de dirección | El **contrato del proyecto COMPILA**, con la cláusula de sellar el edificio, y un botiquín y un disco |

- **Cambios en las salas donde están:**
  - Para hacer sitio, la cintoteca, la tesorería, radiología y el archivo privado se reducen por abajo.
  - Los objetos que quedaban dentro se movieron un poco hacia arriba: el registro de copias, el disco de la cintoteca, el escondite de tesorería, los cartuchos de radiología y la munición del archivo.
- **Texto corregido:** el memorando del director ya no dice que puedes retirarte durante el combate (desde la 0.65 el ascensor se bloquea).

## 2. Resumen final y diario con los datos del mapa nuevo
- **Pantalla final:** antes contaba «sectores visitados / 20» del mapa antiguo. Ahora muestra:
  - dificultad y salud;
  - **salas exploradas** (las del plano, sin pasillos, salas seguras ni secretas);
  - **salas secretas / 12** y expedientes / 6;
  - Momo / 20 y **notas de profesores / 14**;
  - si enfrentaste al director y si recogiste el **recuerdo de Leo**.
- **Diario (J):**
  - **PROGRESO** muestra Momo, secretos, profesores y expedientes, además del director y la armadura.
  - **OBJETIVO** indica las **cuatro salas seguras reales**: 518 (P5), 418 (P4), 211 (P2) y la garita S4.
- **Pausa:** el mismo texto de guardado (antes decía «Security o recepción P1»).
- **Otros textos corregidos:**
  - «Selecciónalo en Otros» pasa a «en Extras».
  - El rótulo del refugio dice «SALA SEGURA» en las salas del mapa nuevo.

## 3. Salas antiguas
- **Estado:** las 20 salas del mapa anterior (`rm_oficina_alan`, `rm_security`…) siguen en el proyecto, pero **ninguna salida del mapa nuevo lleva a ellas**. Lo comprueba el generador: las 11 salas del mapa v2 solo enlazan entre sí, con el prólogo y con el final.
- **Por qué no las borro:**
  - la regla del proyecto exige no eliminar recursos sin una búsqueda completa de referencias;
  - el código y las pruebas antiguas las usan;
  - una partida muy vieja, guardada en Security, todavía las carga.
- **Recomendación:** borrarlas, si se decide, cuando el juego esté cerrado, en una entrega propia.

## 4. Equilibrio de recursos (análisis, sin cambios)
Recuento de lo que hay en el suelo de cada sala; se excluyen los expedientes y lo que dejan los jefes:

| Sala | Enemigos | Pistola | Cartuchos | MP5 | Magnum | AK | Vendas | Botiquín | Discos | Baterías |
|---|---|---|---|---|---|---|---|---|---|---|
| P5 | 7 | 64 | 0 | 0 | 0 | 0 | 5 | 1 | 1 | 3 |
| Despacho | 0 | 24 | 0 | 0 | 0 | 60 | 0 | 2 | 1 | 0 |
| P4 | 6 | 24 | 4 | 0 | 6 | 0 | 4 | 0 | 1 | 2 |
| P3 | 6 | 48 | 8 | 0 | 6 | 0 | 2 | 2 | 1 | 1 |
| P2 | 6 | 0 | 4 | 96 | 6 | 0 | 6 | 1 | 1 | 1 |
| P1 | 7 | 32 | 4 | 24 | 6 | 0 | 2 | 1 | 0 | 0 |
| Sótano | 4 | 24 | 4 | 24 | 3 | 30 | 0 | 1 | 0 | 0 |
| Salas seguras | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 2 | 0 |
| **Total** | **36** | **216** | **24** | **144** | **27** | **90** | **28** | **8** | **7** | **7** |

- **Conclusiones:**
  - Hay munición de sobra para los 36 infectados y los dos jefes en Fácil y Normal.
  - La curación es abundante: 28 vendas (un tercio de la salud cada una) y 8 botiquines.
  - Los 7 discos dan para unos dos guardados por sala segura en Difícil y Profesional. Es justo y obliga a elegir, como en RE.
- **Hoy los recursos no cambian con la dificultad;** solo cambian los infectados, el daño, los discos y la batería.
- **No he tocado nada sin una prueba de juego.** Si las dificultades altas te parecen fáciles, la propuesta es reducir la munición y la curación del suelo en Difícil (un 25 %) y en Profesional (un 40 %).

## Archivos (sobre la 0.68)
- **Juego:**
  - `scr_tlc_mapa_datos`, generado (con `tlc_mapa_secretos_lista`);
  - `scr_tlc_mapa` (contador de secretos y su máximo);
  - `scr_tlc_hud`;
  - `scr_tlc_diario` (resumen final, diario, 4 documentos y pistas);
  - `scr_tlc_fase2`;
  - `scr_tlc_supervivencia`;
  - `obj_gestor_partida/Draw_64` (pausa y versión);
  - `options_windows.yy`.
- **Tools:**
  - `generar_mapas.py` (lista de secretos);
  - `mapas/p2.py`, `p3.py`, `p4.py` y `direccion.py` (salas secretas);
  - `mapas/decoracion.py`;
  - `test_diario.cjs` (resumen nuevo);
  - `test_limpieza.py` (nuevo);
  - `run_validation.py`.
- **Diff:** `PARCHE_0_69.diff`.

## Pruebas
- `run_validation.py`: **35 de 35 suites** (las 34 de antes más `test_limpieza`).
- **`test_limpieza`:**
  - hay 12 salas secretas, cada una con su muro, su elemento de pista y contenido;
  - cada pista remite a una nota que existe;
  - los 5 documentos nuevos tienen texto y aparecen en ARCHIVOS;
  - las pistas están escritas en sus notas;
  - ningún contador de secretos tiene el 12 fijo;
  - ni el diario ni la pausa hablan del mapa antiguo.
- **`test_mapa_v2`:** las 4 salas nuevas son inaccesibles hasta descubrirlas y su contenido es alcanzable después.
- **`test_diario`:** el resumen final reescrito cuenta solo las salas que corresponden y no modifica el estado de la partida.

## Qué comprobar en GameMaker
1. Lee el «registro de copias» en P4. Con la linterna, busca el panel al fondo derecho de la cintoteca y entra en la bóveda.
2. Lee la nota del profesor Valencia (P3, 315) y busca la cámara acorazada en la pared sur de la tesorería 316.
3. En radiología (P2, 213), recorre la pared de abajo con la linterna.
4. En el despacho del director, lee el memorando y busca el panel del archivo privado.
5. El aviso, el plano y el inventario deben mostrar «/ 12» y llegar a 12 al encontrar todas las salas.
6. Termina la partida y revisa el resumen final.

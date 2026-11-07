# Entrega Claude 0.76 — Antibloqueo de hackeos

- **Base:** 0.75 (armas estilo Metal Slug; el usuario aprobó las poses de la vista previa), que va sobre la 0.73 probada.
- **Versión entregada:** 0.76, en `entregas/claude_0_76/work/TheLastCompiler2D.yyp`.
- **Fecha:** 4 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Objetivo
Que nadie se quede atascado si no sabe una pregunta, sin quitarle el valor educativo ni la tensión:
- **Aprender:** se ve la respuesta explicada y queda guardada para repasar.
- **Tensión:** cada fallo sigue haciendo ruido y puede atraer infectados.
- **Sin cambio de pregunta:** el reto de cada cerradura sigue siendo el mismo toda la partida.

## Ayuda escalonada (por cerradura; se conserva al cerrar, al guardar y al cargar)
| Fallo | Qué pasa |
|---|---|
| 1.º | «Respuesta incorrecta.» Al ordenar, también dice qué paso revisar. |
| 2.º | Aparece la **pista**. |
| 3.º | **La pregunta se simplifica** (ver abajo) y se mantiene la pista. |
| 4.º en adelante | **La solución con su explicación**. En la selección, una flecha marca la opción correcta. |

**Cómo se simplifica la pregunta en el 3.er fallo:**
- **Escribir →** pasa a **selección múltiple de 4 opciones**: la respuesta correcta y 3 respuestas escritas de otras preguntas de la **misma materia**. Nunca aparece una alternativa que también sea correcta.
- **Ordenar →** el **primer paso queda colocado** y no se puede borrar.
- **Selección →** se **descartan dos opciones incorrectas** (aparecen en gris, «[descartada]», y no se pueden elegir).

## Registro de repaso (pestaña ARCHIVOS)
- **Qué se guarda:** cada pregunta fallada o puenteada, con su materia, la respuesta correcta y la explicación. Cada pregunta aparece una sola vez y caben hasta 60.
- **Dónde se ve:** en ARCHIVOS, después de los documentos, como «REPASO / MATERIA». La cabecera muestra «DOCUMENTOS n · REPASO m».
- **Guardado:** el registro se guarda con la partida; las partidas anteriores cargan con el registro vacío.

## Kit de puenteo
- **Qué hace:** abre una cerradura electrónica (o un cajón hackeable) sin responder. La respuesta y la explicación quedan en el registro de repaso y en la pantalla de acceso.
- **Cómo se usa:** con **K** en la terminal, antes de iniciar el diagnóstico o durante las preguntas de selección y de ordenar. En las preguntas de escribir, K es una letra.
- **Cantidad:** es escaso. Hay **3 en todo el edificio** (P4, junto a las cintas; P3, en auditoría; P2) y se llevan como máximo 3.
  - En el mapa v3 se reubicarán y se podrán añadir en cajones.
- **Icono:** propio en el suelo y en el inventario (una placa con dos pinzas).

## Archivos (sobre la 0.75)
- **GML:**
  - `scr_generar_hackeo`: `tlc_hack_simplificar`, `tlc_hack_respuestas_escritas`, `tlc_hack_descartada`, `tlc_hack_fijar` y `tlc_hack_registrar`;
  - `scr_tlc_interaccion`:
    - `tlc_hack_abrir`, que comparten la respuesta correcta y el kit;
    - el kit con K;
    - la simplificación en el 3.er fallo;
    - el registro;
    - el dibujo de las opciones descartadas, la flecha de la solución y el texto del kit;
  - `scr_tlc_hud`: `tlc_archivos_lista` y `tlc_archivo_texto` (repaso en ARCHIVOS);
  - `scr_tlc_supervivencia`: nombre, límite, uso y detalle del kit;
  - `scr_tlc_visual`: icono del kit;
  - `scr_tlc_guardado`:
    - el kit es un objeto válido;
    - el campo `registro`, opcional y validado;
  - `scr_tlc_estado`: `global.hack_registro` en la partida nueva.
- **Mapas:** `tools/mapas/p2.py`, `p3.py` y `p4.py` (los 3 kits) y `scr_tlc_mapa_datos` regenerado.
- **Pruebas:**
  - `test_hacks.cjs`:
    - la escalera de ayudas, ahora con el 3.er fallo simplificando la pregunta;
    - casos nuevos: selección con 2 descartadas, ordenar con el primer paso fijo, registro (sin duplicados y máximo 60) y kit (sin kits, con kits, K como letra al escribir y uso en selección);
  - `test_inventario.cjs`: el repaso en ARCHIVOS.
- **Diff:** `PARCHE_0_76.diff`, contra la 0.75.

## Pruebas
`run_validation.py` en una copia temporal: **38 de 38 suites.** Son pruebas del GML con funciones simuladas; no sustituyen ejecutar el juego.

## Qué comprobar en GameMaker
1. **En una puerta electrónica, falla a propósito:**
   - 1.er fallo: aviso;
   - 2.º: pista;
   - 3.º: la pregunta cambia de forma (4 opciones si era de escribir, el primer paso fijo si era de ordenar, 2 opciones en gris si era de selección);
   - 4.º: la solución explicada.
   - Cada fallo hace ruido.
2. **Cierra la terminal y vuelve a abrirla:** la ayuda conseguida se mantiene. Ocurre lo mismo tras guardar y cargar.
3. **En el inventario, pestaña ARCHIVOS:** aparecen las entradas «REPASO / …» con la respuesta y la explicación.
4. **Kit de puenteo:**
   - recoge uno en P4 (junto al disco de las cintas);
   - en una cerradura, pulsa K: se abre, se gasta el kit y aparece la respuesta.
   - Con una pregunta de escribir, la K se escribe como letra.

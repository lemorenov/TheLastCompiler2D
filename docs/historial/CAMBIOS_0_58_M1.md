# Entrega Claude 0.58 — Mapa «La Torre», fase M1 (P5)

- **Base:** 0.57.1, validada por el usuario en GameMaker. La raíz `work/` no se ha tocado.
- **Versión entregada:** 0.58, en `entregas/claude_0_58_m1/work/TheLastCompiler2D.yyp`.
- **Fecha:** 2 de noviembre de 2026 · **Agente:** Claude.
- **Diseño:** `DISENO_MAPA_v2.md` (v2.1, aprobado). Decisiones: disco de respaldo sí, baúl sí, perseguidor no, empresa **LabGit**.
- **Revisión del usuario aplicada (M1b):**
  1. Menos habitaciones: P5 pasa de 31 a 19 espacios visibles.
  2. La linterna y el cuchillo salen de cajones hackeables en la oficina de Alan, como tutorial.
  3. HUD más limpio y de terror.
- **GameMaker:** **no ejecutado.** Todo lo de abajo se ha comprobado con las suites de `tools/`, que no compilan GML.

---

## Qué hay de nuevo al jugar

### 1. Tutorial en la oficina de Alan (501)
Alan empieza a oscuras. El aviso inicial le pide revisar los cajones. **Cada uno de los tres cajones enseña una modalidad de hackeo:**

| Cajón | Modalidad | Reto | Contenido |
|---|---|---|---|
| Junto al archivador (arriba a la derecha) | **Elegir opción** | Linterna = batería **Y** interruptor → `bateria && interruptor` | **Linterna** |
| Esquina inferior izquierda | **Ordenar instrucciones** | Leer código → validar → abrir (entrada, proceso, salida) | **Cuchillo** |
| Centro | **Escribir en terminal** | `intentos <- 1; intentos <- intentos + 1` → `2` | **Llave del archivo** |

- Después, la puerta de la oficina pide un reto aleatorio del banco.
- Los tres retos son fijos para que el tutorial sea siempre el mismo.
- La linterna y el cuchillo aparecen en el panel «Objeto importante obtenido», con la explicación de sus controles.
- **La sala segura 518 ya no tiene la linterna ni el cuchillo:** solo el plano, vendas y un disco.

### 2. P5 compacta: 19 espacios visibles (antes 31)
Piso de 2048×928 (antes 3200×1024). Cada sala tiene una función distinta y no se repiten tipos:

| Fila | Espacios |
|---|---|
| Norte | 501 Alan · 502 Leo · 510 cocina · 511 Lovelace `[;]` · 520 antesala (con 522 baño ejecutivo) · 521 dirección `[{ }]` |
| Centro | 505 copias · 517 baños · 507 **un solo open plan grande** · núcleo y ascensores · 519 IDF `[E]` · 518 sala segura · 523 archivo `[ARCHIVO]` |
| Sur | 513 aula · 514 UX · 512 sala de descanso (futbolín, recreativa) · 516 jefe de desarrollo · 524 escalera de servicio · **535 terraza exterior** (nueva) |

Además hay 2 salas secretas, que se mantienen:
- **Primer servidor**, tras la pared de copias. La linterna revela una grieta.
- **Sala de pánico**, tras el espejo del baño ejecutivo. Primero hay que leer la agenda de la antesala 520.

### 3. HUD de terror
- **Se elimina la barra superior**: ni salud en número, ni lista de controles, ni recuadro permanente de objetivo.
- **Viñeta oscura** en los bordes. Con la salud en peligro **late en rojo**.
- **Electrocardiograma** abajo a la izquierda (BIEN / PRECAUCIÓN / PELIGRO). Late más rápido cuanto peor estás. Solo aparece tras recibir daño o curarte, o si la salud baja del 60 %.
- **Munición** abajo a la derecha. Solo aparece al disparar, recargar, cambiar de arma o quedarse sin balas.
- **Objetivo**: aparece unos segundos al entrar en una sala o al avanzar de etapa, y se desvanece. Con J se consulta el diario completo.
- **Avisos** en una franja translúcida que se desvanece.
- **Indicación «[E] acción»** pequeña y con sombra.
- **Barras de jefe** finas, arriba al centro.
- El texto «SALUD CRÍTICA» desaparece; su función la cumplen la viñeta roja y el electrocardiograma.

### 4. Se mantiene de la primera versión de M1
- Puertas reales, que frenan a los enemigos.
- Placas con el tipo de cerradura.
- Sala segura 518 con baúl.
- Disco de respaldo en Difícil y Profesional.
- Plano dibujado con salas en rojo o azul.
- 11 notas nuevas.
- Llave de vigilancia en el archivo 523.
- La pistola tras la puerta electrónica de la IDF.

## Transición mientras se rehacen los demás pisos (M2–M4)

- La escalera de servicio 524 baja a la sala antigua `rm_escaleras`, y «Subir a P5» vuelve a la 524.
- **Las rooms antiguas de P5 siguen en el proyecto** (no se borra nada), pero ya no se llega a ellas.
- Sus 6 Momo, 2 expedientes y la llave de vigilancia están reubicados en la nueva P5 con los mismos identificadores.
- Lovelace 511 `[;]` y Dirección 521 `[{ }]` siguen cerradas hasta M3. El director se alcanza por la ruta antigua.
- La escalera de evacuación muestra «Cerrado por el otro lado». Es el atajo A1 y se activa en M2.
- **Pendiente de M5:** el resumen final y el plano de las rooms antiguas siguen usando la lista de 20 sectores.

## Compatibilidad

- **Guardado versión 4.** Las partidas de la 0.57.x no cargan; hay que empezar una nueva.
- El perfil (Momo, trajes, AK) se conserva.

## Archivos

**Nuevos:**
- `rooms/rm_p5/`, `rooms/rm_p5_s1/` (generadas)
- `scripts/scr_tlc_mapa/`, `scripts/scr_tlc_mapa_datos/` (generado)
- `tools/generar_mapas.py`, `tools/mapas/p5.py`, `tools/mapas/preview_*.txt`
- `tools/test_mapa_v2.py`, `tools/test_mapa_runtime.cjs`, `tools/mapa_mocks.cjs`

**Modificados (juego):**
- `TheLastCompiler2D.yyp`
- `obj_cajon_llave`: `Create_0`, `Step_0`
- `obj_gestor_partida`: `Other_4`, `Step_0`, `Draw_64`
- `obj_infectado/Step_0`
- `obj_puerta_llave/Draw_64`
- `obj_tlc_elemento`: `Draw_0`, `Step_0`
- `obj_tlc_luz/Draw_64`
- `options_windows.yy`
- Scripts: `scr_generar_hackeo`, `scr_tlc_diario`, `scr_tlc_estado`, `scr_tlc_fase2`, `scr_tlc_guardado`, `scr_tlc_hud`, `scr_tlc_interaccion`, `scr_tlc_mundo`, `scr_tlc_prologo`, `scr_tlc_supervivencia`, `scr_tlc_visual`

**Modificados (tools):**
- `run_validation.py`
- Arneses `test_acceso`, `test_diario`, `test_domain`, `test_fase1a`, `test_fase2`, `test_prologo` y `test_visual`. Se añadieron *mocks* del mapa y las expectativas de comportamientos que cambian a propósito:
  - el prólogo lleva a `rm_p5`;
  - guardar en Profesional exige un disco;
  - la versión ya no está fijada;
  - la posición del aviso.

Diff completo: `PARCHE_0_58_M1.diff`.

## Cómo se construye P5

```
python tools/generar_mapas.py      # rooms .yy + scr_tlc_mapa_datos.gml + preview ASCII
python tools/test_mapa_v2.py       # valida progresión, accesos, cajones y bloqueos (BFS)
```

**Para cambiar P5, edita `tools/mapas/p5.py` y vuelve a generar. No toques `rm_p5.yy` ni `scr_tlc_mapa_datos.gml` a mano.**

## Pruebas ejecutadas

- `run_validation.py`: **28 de 28 suites.** `validate_project` pasa sin errores (13 508 comprobaciones).
- **`test_mapa_v2`:**
  - todas las zonas alcanzables (salvo 511 y 521, que esperan llaves de M3);
  - cada uno de los 3 cajones se puede usar desde abajo, contando las cajas de colisión reales del escritorio y los cajones;
  - los secretos no se pueden entrar sin descubrirlos;
  - ninguna puerta tapada;
  - los 3 objetos de fase 2 reubicados se pueden alcanzar.
- **`test_mapa_runtime` (13 casos):**
  - guardado v4 en la sala segura (con `pointer_null`), disco de respaldo, baúl, límites de la room, rechazo de partidas v3 y plano rojo/azul;
  - **nuevo:** los retos de los cajones son válidos y cubren las tres modalidades (con sus respuestas comprobadas);
  - **nuevo:** temporizadores de aparición y desvanecimiento del HUD.

## Qué comprobar en GameMaker (tú)

1. **Abrir y compilar** `entregas/claude_0_58_m1/work/TheLastCompiler2D.yyp`. Si hay error, copia el texto completo.
2. **Nueva partida → TAB → ENTER:** oficina 501 a oscuras, con el aviso de los cajones.
3. **Los tres cajones:**
   - en cada uno, la primera E abre el hackeo;
   - la segunda E, tras resolverlo, da el objeto;
   - la linterna se enciende con F;
   - el cuchillo ataca con clic.
4. **HUD:** al empezar no debe verse casi nada. Recibir un golpe muestra el electrocardiograma. Disparar muestra la munición durante unos segundos.
5. Puerta de la oficina, pasillo norte y sala segura 518: **guardar, baúl y plano (M)**.
6. **Secretos:**
   - linterna sobre la pared sur de copias 505;
   - agenda de la 520 y después el espejo del baño ejecutivo.
7. Terraza 535 y escalera 524 → P4 (antigua) → volver a subir.
8. **Difícil:** guardar sin disco (debe negarse) y con disco (lo consume).
9. **Anotar:**
   - tirones;
   - muebles mal dibujados;
   - textos que se salen;
   - puertas que no encajan en su hueco;
   - si el HUD se lee bien o si falta algo que echas de menos.

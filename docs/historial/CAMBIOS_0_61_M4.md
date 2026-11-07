# Entrega Claude 0.61 — Mapa «La Torre», fase M4 (sótano)

- **Base:** 0.60, probada por el usuario en GameMaker («todo funciona») y **promovida a base**. La 0.58 está en `respaldos/base_0_58/`.
- **Versión entregada:** 0.61, en `entregas/claude_0_61_m4/work/TheLastCompiler2D.yyp`.
- **Fecha:** 2 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.** Todo lo de abajo se ha comprobado con las suites de `tools/`, que no compilan GML.

---

## Qué hay de nuevo

**Toda la campaña transcurre ahora en el mapa nuevo,** de la oficina de Alan al carro:

```
P5 → P4 → P3 → P2 → P1 (monumento) → SÓTANO (garita S4 → Leo → plaza 17) → epílogo
```

### Sótano (`rm_sotano`), 8 espacios y un secreto
| Espacio | Juego |
|---|---|
| **Sala técnica bajo el monumento** | Se llega por la escotilla del Primer Compilador. Un panel confirma que la energía auxiliar está restaurada. |
| **Cuarto de bombas** | Agua en el suelo, escondite y munición. |
| **Parqueadero A** (norte) | Autos aparcados en batería, columnas, dos infectados. |
| **Rampa vehicular** | Cerrada por la cuarentena (barrera soldada), con una nota. |
| **Vestíbulo de ascensores** | El mismo núcleo que en todo el edificio. Une el parqueadero A con el B. |
| **Montacargas** | Sube a P4. **Atajo de vuelta** hasta la sala segura S2. |
| **Trastero** | Munición de MP5. |
| ◆ **Garaje del director** | Secreto. La pista está en su diario (sala de pánico de P5). Dentro: munición AK, una nota y el Momo 09. |
| **Parqueadero B** (sur) | **Encuentro con Leo**, con columnas para cubrirse de sus embestidas, y el **carro de Alan en la plaza 17**. |

### Garita S4: última sala segura (`rm_sotano_s4`)
- Room aparte, con la puerta al parqueadero B, **justo antes de Leo**. Tiene guardado, baúl, vendas y un disco de respaldo.
- Si mueres contra Leo, vuelves aquí y no a P2.

### Montacargas P4 ⇄ sótano
- En P4, el montacargas 420 funciona **en cuanto el Primer Compilador está activado**, porque devuelve la energía auxiliar. Antes avisa: «Cerrada: el Primer Compilador (faltan módulos)».

### Leo, en el mapa nuevo
- El encuentro funciona igual que antes: se llama con E, línea roja de aviso, embestida, recuperación y barra de vida.
- Ahora es en el sótano nuevo, y Leo aparece al oeste del parqueadero B.
- El guardado acepta a Leo en `rm_sotano`. La barra del jefe y el objetivo reconocen la room nueva.
- Al vencerlo, el carro de la plaza 17 lleva al epílogo, como siempre.

## Transición
- El parqueadero antiguo (`rm_parqueadero`) **sigue en el proyecto**, pero ya no se llega a él. Su Momo 09 está ahora en el garaje del director.
- Con esto, **todas las rooms antiguas de exploración quedan fuera de la ruta.** Su limpieza (borrar o archivar) se decidirá en M5, tras buscar referencias y como recomiendan las reglas del proyecto.

## Estado del mapa nuevo
- **6 pisos o niveles:** P5, P4, P3, P2, P1 y sótano.
- **4 salas seguras:** S1 (P5), S2 (P4), S3 (P2), S4 (sótano).
- **7 salas secretas de 12.**
- **3 atajos:** A1 (evacuación P3 ⇄ P5), A2 (escalera mecánica P1 ⇄ P2) y el montacargas (P4 ⇄ sótano).
- **20 Momo y 6 expedientes**, todos reubicados en rooms alcanzables.

## Compatibilidad
Las partidas de la 0.58, 0.59 y 0.60 (versión 4) siguen cargando.

## Archivos (sobre la 0.60)

**Nuevos:**
- `rooms/rm_sotano/`, `rooms/rm_sotano_s4/` (generadas)
- `tools/mapas/sotano.py`

**Modificados (juego):**
- `TheLastCompiler2D.yyp`
- `obj_gestor_partida`: `Other_4` y `Draw_64`
- `options_windows.yy`
- Scripts:
  - `scr_tlc_mundo`: Leo en el sótano y `tlc_spawn_leo` con posición;
  - `scr_tlc_guardado`: Leo válido en `rm_sotano`;
  - `scr_tlc_hud`: barra de Leo;
  - `scr_tlc_diario`: objetivos, rutas y 3 notas;
  - `scr_tlc_mapa`: dibujo de autos, líneas, barrera, rampa, plaza 17 y asfalto;
  - `scr_tlc_mapa_datos` (generado).

**Modificados (tools):**
- `generar_mapas.py`
- `test_mapa_v2.py`: los requisitos de las salidas se comprueban al final, porque se pueden conseguir más tarde y volver, como el montacargas.
- `test_mapa_runtime.cjs`: 2 casos nuevos.
- `test_diario.cjs`
- `mapa_mocks.cjs`
- `mapas/p4.py`, `mapas/p1.py`

Diff: `PARCHE_0_61_M4.diff`.

## Pruebas ejecutadas
- `run_validation.py`: **28 de 28 suites.** `validate_project` pasa sin errores (13 730 comprobaciones).
- **`test_mapa_v2`:**
  - recorre los 10 espacios del mapa en orden de campaña;
  - todo es alcanzable;
  - los 5 requisitos de salida (tarjeta, fusible, pase, monumento y montacargas) se pueden conseguir;
  - el garaje secreto no se puede entrar sin descubrirlo.
- **`test_mapa_runtime` (23 casos, 2 nuevos):**
  - guardado en S4 con Leo herido en el sótano;
  - el montacargas depende del monumento;
  - Leo y el carro están en el parqueadero B;
  - aparición de Leo en el sótano.

## Qué comprobar en GameMaker (tú)
1. Compilar.
2. **Cargar una partida guardada en S3 (P2)** o jugar hasta P1 y activar el monumento.
3. Bajar por la escotilla: llegas a la sala técnica. Recorre el parqueadero A, la rampa y el trastero.
4. Volver a P4 por el montacargas y bajar de nuevo.
5. Entrar a la garita S4 y guardar.
6. **Enfrentar a Leo en el parqueadero B:** comprueba que las columnas sirven de cobertura y que la barra aparece arriba. **Muere a propósito una vez** y verifica que cargas en S4.
7. Vencer a Leo, subir al carro en la plaza 17, ver el epílogo y volver al título.
8. **Secreto:** leer el diario del director (sala de pánico de P5) y examinar la pared del trastero con la linterna.

# Entrega Claude 0.60 — Mapa «La Torre», fase M3 (P2 y P1)

- **Base:** 0.59 (M2), **todavía sin probar en GameMaker.** La base oficial sigue siendo la 0.58. Esta entrega incluye M2 + M3.
- **Versión entregada:** 0.60, en `entregas/claude_0_60_m3/work/TheLastCompiler2D.yyp`.
- **Fecha:** 2 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.** Todo lo de abajo se ha comprobado con las suites de `tools/`, que no compilan GML.
- **Diffs:**
  - `PARCHE_0_60_M3_sobre_0_59.diff`: solo M3.
  - `PARCHE_0_60_sobre_base_0_58.diff`: M2 + M3 respecto a la base actual.

---

## Resultado: la ruta crítica completa ya está en el mapa nuevo

```
P5 (cajones, S1) → P4 (tarjeta, llave #, llave hemeroteca, módulo RED, S2)
 → P3 (fusible, módulo DATOS, atajo A1)
 → P2 (módulo LÓGICA, llave de cuarentena → pase, S3)
 → P1 (MONUMENTO + 3 módulos → acceso de mantenimiento)
 → sótano / parqueadero (Leo, room antigua) → carro → epílogo
```

- La antigua cadena «llave de vigilancia → llave del parqueadero» queda sustituida por **el monumento con los tres módulos**, como en el diseño.
- La sala de vigilancia sigue cerrada con la llave de vigilancia de P5. Ahora **muestra en las cámaras qué módulos te faltan.**

## P2 — I+D y servicio médico (15 espacios, sala segura y un secreto)
- **Topología propia:**
  - La galería del atrio es una **sala de espera clínica**, con filas de asientos y triaje.
  - Bajo la galería, **sin pasillo**, se entra directamente a cuarentena, descontaminación y gimnasio.
  - Al este del vacío está la **escalera mecánica** que baja a P1.
- **Espacios:** laboratorio 201 `[E: reto «orden» fijo]` (**módulo LÓGICA** y llave `{ }`) · usabilidad 202 · prototipos 203 · sala limpia 204 · sala de pruebas 205 `[#]` (expediente R.P.D.) · biobanco 206 · enfermería 210 (llave de cuarentena) · farmacia 212 · cuarentena 215 `[llave de cuarentena]` (**pase**) · descontaminación 216 · gimnasio 217 · radiología 213 · servidores de I+D 219 (**MP5**).
- **Sala segura S3:** consultorio médico 211, room aparte con baúl y la puerta en el pasillo norte.
- **Secreto ◆:** sala de observación, tras el espejo unidireccional de la 202. La pista está en el informe de la sesión. Dentro: grabaciones (lore central) y munición de MP5.

## P1 — Vestíbulo (13 espacios y un secreto; sin sala segura)
- **Topología propia:** todo el oeste es un **gran vestíbulo de doble altura** hasta la fachada de vidrio (luz de atardecer), sin pasillos. Tiene columnas, recepción, torniquetes y la escalera mecánica.
- **El Primer Compilador**, en el centro del atrio. Sus ranuras se ven:
  - **rojas** si falta el módulo;
  - **ámbar** si ya lo tienes;
  - **verdes** cuando está activado.

  Al examinarlo dice qué módulos faltan. Con los tres, se abre el acceso de mantenimiento de su base, que baja al sótano.
- **Espacios:** comedor 101 (**horda: 4 infectados de oído fino**) · cocina 102 · auditorio 105 `[;]` · exposiciones 107 (historia del monumento) · guardería 108 · seguridad física 110 `[E: reto «orden» fijo]` (Magnum) · vigilancia 109 `[llave de vigilancia]` (cámaras y expediente «SIETE MINUTOS») · barra de café 104 (mensaje de Leo) · primeros auxilios 112 · correo 111 · visitas 113.
- **Secreto ◆:** cuarto del vigilante nocturno, tras la taquilla del fondo de la 110 (se descubre con la linterna).
- **Atajo A2:** la escalera mecánica se desbloquea desde P1 y sube a P2. Después se puede bajar desde P2.

## Coherencia del edificio
- Núcleo (evacuación, ascensores) y escalera de servicio **en las mismas coordenadas en los 5 pisos**.
- El **atrio** es el mismo rectángulo en P4 (vidrio), P3 y P2 (vacío) y P1 (suelo del vestíbulo), con el **monumento centrado debajo**.
- Ambas cosas las comprueba `test_mapa_runtime`.

## Transición
- Las rooms antiguas de P2 y P1 (laboratorio, enfermería, cuarentena, pruebas, recepción y vigilancia) **siguen en el proyecto**, pero ya no se llega a ellas.
- **Reubicados con los mismos identificadores:**
  - 6 Momo (07, 08, 17, 18, 19 y 20);
  - 2 expedientes;
  - la llave `;` y la llave `{ }`;
  - la MP5, la Magnum y los pickups.
- **El parqueadero (Leo) sigue siendo la room antigua.** Se entra por el monumento y su salida sube al vestíbulo.
- **Pendiente para M4:**
  - sótano nuevo con la garita S4 (sala segura antes de Leo; ahora la última es S3, en P2);
  - montacargas P4 ⇄ sótano;
  - los secretos restantes.
- **Pendiente para M5:** resumen final y textos de la lista de 20 sectores antigua.

## Compatibilidad
Las partidas de la 0.58 y la 0.59 (versión 4) siguen cargando.

## Archivos (sobre la 0.59)

**Nuevos:**
- `rooms/rm_p2/`, `rooms/rm_p2_s3/`, `rooms/rm_p1/` (generadas)
- `tools/mapas/p2.py`, `tools/mapas/p1.py`

**Modificados (juego):**
- `TheLastCompiler2D.yyp`
- `obj_gestor_partida`: `Other_4` y `Draw_64`
- `obj_tlc_elemento`: `Step_0` (monumento) y `Draw_0`
- `options_windows.yy`
- Scripts:
  - `scr_tlc_diario`: etapa 5 = monumento, rutas de P2 y P1, 8 notas nuevas y cámaras dinámicas;
  - `scr_tlc_estado`: retos fijos en P2 y P1;
  - `scr_tlc_fase2`: expedientes y nombres;
  - `scr_tlc_mapa`: monumento, columnas, escalera mecánica, torniquetes, fachada, escenario, espejo, suelo clínico y sala segura con puerta al norte;
  - `scr_tlc_mapa_datos` (generado);
  - `scr_tlc_mundo`: sótano por el monumento, vuelta desde el parqueadero y tipos de enemigo.

**Modificados (tools):**
- `generar_mapas.py`
- `test_mapa_v2.py`: monumento, llaves de fase 2 y room antigua del parqueadero.
- `test_mapa_runtime.cjs`: 4 casos nuevos.
- `test_diario.cjs`: etapas.
- `mapa_mocks.cjs`
- `mapas/p3.py`: baja a la P2 nueva.

## Pruebas ejecutadas
- `run_validation.py`: **28 de 28 suites.** `validate_project` pasa sin errores (13 674 comprobaciones).
- **`test_mapa_v2`:** recorre los 8 espacios del mapa en orden de campaña, acumula llaves (incluidas las que coloca la fase 2) y **activa el monumento solo con los tres módulos**. Todo es alcanzable, salvo lo que espera llaves posteriores.
- **`test_mapa_runtime` (21 casos, 4 nuevos):**
  - el monumento informa de los módulos que faltan;
  - S3 sí permite guardar y P1 no;
  - el sótano solo se abre con el monumento;
  - el atajo A2 es recíproco;
  - el núcleo está alineado en P2 y P1;
  - el monumento está centrado bajo el atrio.

## Qué comprobar en GameMaker (tú)
1. Compilar. Si hay error, copia el texto completo. **Esta prueba cubre también M2**, que no se había probado.
2. Recorrido completo: P5 → P4 → P3 → P2 → P1 → monumento → sótano → Leo → carro → epílogo.
3. **P2:**
   - laboratorio (reto «orden» y módulo LÓGICA);
   - enfermería → cuarentena (pase);
   - S3;
   - espejo de usabilidad (secreto).
4. **P1:**
   - el vestíbulo y su ambiente;
   - el comedor (¿la horda se siente peligrosa?);
   - vigilancia (cámaras con los módulos que faltan);
   - el monumento (colores de las ranuras y mensaje);
   - la escalera mecánica (atajo A2).
5. **Morir contra Leo:** se carga desde S3 (P2). Cuenta si el regreso se hace demasiado largo; la garita S4 de M4 lo resolverá.
6. **Anotar:**
   - tirones (el vestíbulo es la sala más grande y con más enemigos a la vez);
   - textos que se salen;
   - puertas mal encajadas;
   - **sensación de repetición** entre pisos.

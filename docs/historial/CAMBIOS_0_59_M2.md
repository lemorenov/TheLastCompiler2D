# Entrega Claude 0.59 — Mapa «La Torre», fase M2 (P4 y P3)

- **Base:** 0.58, probada por el usuario en GameMaker («me parece genial») y **promovida a base**. La 0.57.1 está en `respaldos/base_0_57_1/`.
- **Versión entregada:** 0.59, en `entregas/claude_0_59_m2/work/TheLastCompiler2D.yyp`.
- **Fecha:** 2 de noviembre de 2026 · **Agente:** Claude.
- **Peticiones del usuario:**
  1. Ascensores en una ubicación más realista.
  2. Continuar con M2.
  3. Que los pisos no se vuelvan repetitivos.
- **GameMaker:** **no ejecutado.** Todo lo de abajo se ha comprobado con las suites de `tools/`, que no compilan GML.

---

## 1. Núcleo realista (P5, P4 y P3)

En un edificio real, escaleras y ascensores ocupan **la misma posición en todos los pisos**, porque son huecos verticales. Ahora es así:

- **Escalera de evacuación** al oeste del núcleo, con su puerta cortafuegos al **pasillo norte**.
- **Vestíbulo de ascensores** que atraviesa el núcleo de pasillo norte a pasillo sur, con **dos baterías de tres ascensores enfrentadas**. Uno tiene las puertas forzadas: se ve el hueco.
- **Escalera de servicio** en la misma caja (524) en cada piso.
- En P5, el vestíbulo antiguo (que solo daba al sur) se sustituye por este. El open plan ya no conecta con él directamente.

## 2. Pisos distintos entre sí

Mismo edificio, misma huella y mismo núcleo, pero **topología e identidad diferentes**:

| Piso | Organización | Identidad | Sala con personalidad |
|---|---|---|---|
| **P5** | Oficinas en filas alrededor de un pasillo en anillo | Fluorescentes, cubículos | Terraza exterior |
| **P4** | **Sin pasillo al oeste**: dos naves técnicas, el centro de datos (racks en filas) y la sala del lucernario. Al este, un pasillo técnico corto | Frío, LEDs, ruido | **Pasarela sobre el vidrio del atrio**: se ve el monumento tres pisos más abajo |
| **P3** | **Balcón alrededor del vacío del atrio** al oeste; despachos de madera en el resto | Biblioteca, silencio | Balcón con el monumento abajo y estanterías altas en la hemeroteca |

### P4 — Infraestructura (14 espacios visibles, sala segura y un secreto)
- **Espacios:** centro de datos 411 · sala del lucernario 410 · NOC 401 `[E]` · help desk 402 · cuarto eléctrico 407 `[E]` · administrador de sistemas 415 · servidores antiguos 419 · taller 406 · almacén 404 `[#]` · vestuarios 409 `[;]` · cintoteca 416 · baños inundados 421 · escalera 524 · montacargas 420.
- **Sala segura S2:** oficina del turno de TI 418 (room aparte, con baúl).
- **Secreto ◆:** el «rack 7» de los servidores antiguos esconde el **Laboratorio R.P.D.** Hay que leer el PC del administrador (415) y examinar el rack con la linterna. Dentro: expediente «HELLO WORLD» y un Momo.

### P3 — Administración y archivo (15 espacios visibles y un secreto; sin sala segura)
- **Espacios:** RR.HH. 301 · legal 304 · hemeroteca 306 `[llave de hemeroteca]` · juntas 312 `[{ }]` · marketing 318 · biblioteca técnica 319 · balcón del atrio · depósito de estanterías 307 `[E: SQL]` · contabilidad 314 `[#]` · correo 309 · auditoría 315 · entrevistas 303 · tesorería 316 · baños 320 · escalera 524 · microfilm 321.
- **Secreto ◆:** **Bóveda del archivo**, tras la última estantería del depósito. La pista está en la proyección de microfilm (321). Dentro: expediente «EL ÚLTIMO COMPILADOR» y munición Magnum.
- **Sin sala segura, a propósito:** es el tramo de tensión entre S2 (P4) y P2.

## 3. Progresión de M2 (estilo RE, con llaves entre pisos)

```
P5 escalera 524 → P4
P4: 407 (hackeo) → TARJETA
    406 taller → LLAVE #
    404 almacén [#] → LLAVE DE HEMEROTECA
    401 NOC (hackeo) → MÓDULO RED
    ★ S2 (418)
P4 escalera 524 (lector de tarjeta) → P3
P3: 306 hemeroteca [llave de P4] → FUSIBLE
    307 depósito (reto SQL fijo) → MÓDULO DATOS
    puerta de evacuación → ATAJO A1 (P3 ⇄ P5)
P3 escalera 524 (fusible) → P2 (laboratorio antiguo)
```

- **Atajo A1:** desde P3, la puerta de evacuación se desatranca y sube directamente a P5, junto a la sala segura S1, sin pasar por P4. Una vez abierta, también se puede bajar desde P5.
- **Módulos de núcleo:** RED (P4) y DATOS (P3) ya se recogen y aparecen en el inventario. El tercero (LÓGICA) y el monumento llegan en M3.
- **Escopeta y cartuchos:** ahora en contabilidad 314 `[#]`, que se abre con la llave # de P4.

## 4. Llaves con símbolo y el director (adelantado de M3)

- **Llave `{ }`:** en el laboratorio de P2 (room antigua). Abre la dirección 521 de P5 y la sala de juntas 312 de P3.
- **Llave `;`:** en recepción P1 (room antigua). Abre Lovelace 511 de P5 y los vestuarios 409 de P4.
- **Director:** dentro de la dirección 521 hay una puerta al despacho privado (`rm_direccion`, el jefe opcional de siempre). Al salir se vuelve a la 521. Ya no depende de la escalera antigua.

## Transición

- Las rooms antiguas de P4 y P3 (infraestructura, datos, mantenimiento, almacén, hemeroteca) y la escalera antigua **siguen en el proyecto** (no se borra nada), pero ya no se llega a ellas.
- **Reubicados con los mismos identificadores** en las rooms nuevas:
  - 6 Momo (04, 05, 06, 13, 14, 15);
  - 2 expedientes;
  - la llave de hemeroteca;
  - la escopeta y sus cartuchos.
- P3 baja al laboratorio antiguo de P2, y la salida «Subir» de ese laboratorio vuelve a la escalera 524 de P3.
- **Pendiente para M3:** P2 y P1 nuevas, el monumento, el módulo LÓGICA y el atajo A2.

## Compatibilidad

Las partidas de la 0.58 (versión 4) siguen cargando: el formato de guardado no ha cambiado.

## Archivos

**Nuevos:**
- `rooms/rm_p4/`, `rooms/rm_p4_s2/`, `rooms/rm_p3/` (generadas)
- `tools/mapas/p4.py`, `tools/mapas/p3.py`, `tools/mapas/__init__.py`, previews

**Modificados (juego):**
- `TheLastCompiler2D.yyp` (3 rooms)
- `obj_gestor_partida`: `Other_4` y `Draw_64` (versión)
- `obj_tlc_elemento/Step_0` (módulos)
- `options_windows.yy`
- Scripts: `scr_tlc_diario` (etapas, rutas y 10 notas nuevas), `scr_tlc_estado` (reto SQL fijo en P3), `scr_tlc_fase2` (expedientes reubicados, nombres y pistas de llaves y módulos), `scr_tlc_hud` (inventario con llaves con símbolo y módulos), `scr_tlc_mapa` (dibujo del núcleo, vidrio, atrio, charcos, montacargas y climatizadores; campo `atajo`), `scr_tlc_mapa_datos` (generado), `scr_tlc_mundo` (enlaces con P2, P1 y el director; llaves `{ }` y `;`)

**Modificados (tools):**
- `generar_mapas.py`
- `test_mapa_v2.py`: llaves acumuladas entre pisos y salidas con requisito.
- `test_mapa_runtime.cjs`: 4 casos nuevos.
- `test_diario.cjs`: los objetivos ahora apuntan a P4 y P3.
- `mapas/p5.py`: núcleo, escalera hacia P4, atajo A1 y puerta del director.

Diff completo: `PARCHE_0_59_M2.diff`.

## Pruebas ejecutadas

- `run_validation.py`: **28 de 28 suites.** `validate_project` pasa sin errores (13 591 comprobaciones).
- **`test_mapa_v2`**, recorriendo P5 → S1 → P4 → S2 → P3 en orden y acumulando llaves:
  - todas las zonas son alcanzables, salvo las que esperan una llave posterior: 511 y 521 en P5, 409 en P4 y 312 en P3;
  - toda salida con requisito exige algo que ya se puede tener (tarjeta, fusible);
  - secretos y objetos reubicados se pueden alcanzar.
- **`test_mapa_runtime` (17 casos, 4 nuevos):**
  - guardado en S2;
  - P3 no permite guardar;
  - **el núcleo está alineado** (vestíbulo, evacuación, baterías y escalera en las mismas coordenadas en P5, P4 y P3);
  - el atajo A1 es recíproco;
  - la cadena de escaleras exige tarjeta y fusible;
  - el reto SQL fijo en P3.

## Qué comprobar en GameMaker (tú)

1. Compilar y **cargar una partida de la 0.58** guardada en S1. Debe funcionar.
2. **Ascensores de P5:** el vestíbulo cruza de norte a sur, con ascensores a ambos lados y la puerta de evacuación en el pasillo norte.
3. **P4:**
   - la pasarela sobre el vidrio;
   - el NOC (hackeo y módulo RED);
   - el cuarto eléctrico (tarjeta);
   - el taller, luego el almacén (llave de hemeroteca);
   - la sala segura 418 (baúl con lo de S1);
   - el secreto: leer el PC del administrador 415 y después linterna sobre el rack de los servidores antiguos 419.
4. **P3:**
   - asomarse al balcón;
   - la hemeroteca (fusible);
   - el depósito (reto SQL y módulo DATOS);
   - desatrancar la evacuación y comprobar que lleva a P5;
   - el microfilm y la bóveda secreta.
5. Bajar a P2 con el fusible y volver a subir a P3.
6. **Anotar:** tirones en el centro de datos (la room con más enemigos y racks), textos que se salen, puertas mal encajadas y **cualquier sensación de repetición**.

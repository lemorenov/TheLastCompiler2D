# Entrega Claude 0.62 — Nombres solo en el mapa, extras ocultos y luces titilantes

- **Base:** 0.61, probada por el usuario («funciona») y **promovida a base**. La 0.60 está en `respaldos/base_0_60/`.
- **Versión entregada:** 0.62, en `entregas/claude_0_62/work/TheLastCompiler2D.yyp`.
- **Fecha:** 2 de noviembre de 2026 · **Agente:** Claude.
- **Puntos de la visión del usuario:** 10, 4 y 8.
- **GameMaker:** **no ejecutado.**

## (10) Los nombres de las salas solo se ven en el mapa
- **Fuera del escenario:**
  - el nombre y el número de cada sala;
  - la placa de cada puerta;
  - «ESCALERA DE SERVICIO»;
  - «ASCENSORES FUERA DE SERVICIO»;
  - el cartel «518 SALA SEGURA»;
  - el título sobre el monumento;
  - el texto «SALA SEGURA» del HUD.
- **Lo que queda es información del mundo, no un rótulo de interfaz:**
  - **Puertas con llave:** el símbolo grabado en el muro junto a la puerta (`;`, `{ }`, `#`, y `o-` para las llaves normales), como las cerraduras con palo de la comisaría de RE2. Así se reconoce la cerradura antes de tener la llave.
  - **Sala segura:** un piloto verde junto a la puerta.
  - **Escalera de evacuación:** una señal verde de salida de emergencia.
  - **«PLAZA 17»:** sigue pintada en el suelo del parqueadero, porque forma parte de la historia.
- **El plano (M)** conserva números, nombres, estado rojo o azul y la posición de Alan.

## (4) Desbloqueables ocultos
- En Otros aparece **«EXTRAS 0 / 3»**. Cada extra se muestra como **«???»** hasta conseguirlo.
- Ya no se dice cómo conseguirlos: antes ponía «encuentra los 6 expedientes», «encuentra las 20 figuras» o «recompensa del director».
- **Al desbloquearlos aparecen:**
  - «Uniforme R.P.D.»;
  - «Armadura Momo (-30 % de daño)»;
  - «AK-47 y traje elegante».
- La línea de ayuda dice «Explora LabGit para descubrirlos» hasta que tienes un traje extra; entonces cambia a «E - Cambiar traje».

## (8) Fluorescentes dañados
- Tres zonas por piso tienen **luz de techo propia que titila**:

  | Piso | Zonas |
  |---|---|
  | P5 | Open plan, cocina y pasillo sur |
  | P4 | Centro de datos, baños inundados y pasillo de servicio |
  | P3 | Correo, baños y pasillo norte |
  | P2 | Enfermería, galería de espera y cuarentena |
  | P1 | Comedor de la horda, correo y pasillo sur |
  | Sótano | Parqueaderos A y B, y cuarto de bombas |

- **Comportamiento:** la luz está encendida casi siempre e **ilumina toda la sala**, aunque Alan no esté dentro. De vez en cuando llega una **ráfaga de parpadeos** y algún **tramo a oscuras**.
- Cada zona tiene su propio ritmo, así que no parpadean todas a la vez.
- Las salas seguras no parpadean.
- **Cómo funciona en GML:** la sombra de pantalla se dibuja en una *surface*. Para cada zona encendida se «resta» un rectángulo de oscuridad en esa *surface* (mismo método que la linterna), con una intensidad calculada por `tlc_luz_rota()`. Ver `scr_tlc_mapa`.

## Archivos (sobre la 0.61)
- **Juego:**
  - `obj_gestor_partida/Draw_64` (menú de extras y versión);
  - `obj_tlc_luz/Draw_64` (luces de zona);
  - `options_windows.yy`;
  - `scr_tlc_hud` (sin «SALA SEGURA»);
  - `scr_tlc_mapa` (`tlc_luz_rota`, `tlc_mapa_luces` y textos retirados);
  - `scr_tlc_mapa_datos` (generado);
  - `scr_tlc_perfil` (`tlc_extras_desbloqueados`).
- **Tools:**
  - `generar_mapas.py` (sin rótulos de nombre; símbolos de cerradura; campo `parpadeo`);
  - `mapas/*.py` (zonas con fluorescentes dañados);
  - `test_mapa_runtime.cjs` (3 casos nuevos);
  - `mapa_mocks.cjs`.
- **Diff:** `PARCHE_0_62.diff`.

## Pruebas
- `run_validation.py`: **28 de 28 suites.** `validate_project` pasa sin errores.
- **`test_mapa_runtime` (26 casos, 3 nuevos):**
  - en ninguna room hay rótulos de nombre, y hay exactamente un símbolo por puerta con llave;
  - las zonas que parpadean existen;
  - la luz pasa por los tres estados (apagada, floja y encendida) y está encendida más del 60 % del tiempo;
  - el menú de extras tiene tres «???» y ninguna pista de cómo conseguirlos.

## Qué comprobar en GameMaker
1. Recorrer P5: no debe verse ningún nombre de sala, y las puertas `[;]` y `[{ }]` llevan su símbolo en el muro.
2. Pulsar M: el plano conserva números y nombres.
3. Open plan y cocina: la luz parpadea de vez en cuando. Comprueba si te parece demasiado o demasiado poco.
4. Menú → Otros: «EXTRAS 0 / 3» y tres «???». Si tienes un perfil con extras ya desbloqueados, deben aparecer con su nombre.

# Entrega Claude 0.71 — Ajustes de Alan v2: la misma cabeza en los tres trajes y R.P.D. con mangas largas y guantes

- **Base:** 0.70 (en `entregas/claude_0_70/`, sin probar), que incluye la 0.68 y la 0.69.
- **Versión entregada:** 0.71, en `entregas/claude_0_71/work/TheLastCompiler2D.yyp`.
- **Fecha:** 3 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Cambios pedidos
1. **La cabeza del traje original en todos los trajes.** Antes, el elegante y el R.P.D. tomaban la cabeza de sus sprites provisionales, que es distinta (el elegante tenía gafas). Ahora los tres trajes usan, píxel a píxel, la cabeza del traje original en cada dirección.
2. **R.P.D. con mangas largas y guantes negros:**
   - las mangas azul marino llegan hasta la muñeca;
   - las manos llevan guantes negros, tanto en los sprites como en los brazos que dibuja el juego al empuñar un arma.

## Archivos (sobre la 0.70)
- **Tools:** `generar_alan.py`.
  - `TRAJE_CABEZA = 'original'`;
  - la paleta del R.P.D. tiene `manga` 6 y `guante`.
- **Sprites regenerados:** los 6 sprites `spr_alan2_elegante_*` y `spr_alan2_rpd_*`. Los del traje original no cambian.
- **Juego:**
  - `scr_tlc_fase2`: en `tlc_alan2_brazos`, manga corta solo en el traje original y guantes en el R.P.D.;
  - versión en el menú y en `options_windows.yy`.
- **Pruebas:**
  - `test_alan2.cjs`: mangas y color de las manos por traje;
  - `test_alan2.py`: la cabeza es idéntica en los tres trajes; R.P.D. con manga larga y guantes.
- **Documentos:** `docs/ALAN_V2.png` y los GIF, regenerados.
- **Diff:** `PARCHE_0_71.diff`, sin los PNG.
- **Los 36 sprites provisionales siguen sin tocar.**

## Pruebas
- `run_validation.py`: **37 de 37 suites.**

## Qué comprobar en GameMaker
1. En Extras (E), cambia de traje: los tres deben tener la misma cabeza.
2. Con el R.P.D., camina y empuña un arma: mangas largas y guantes negros.

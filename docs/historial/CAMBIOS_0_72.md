# Entrega Claude 0.72 — Ojos iguales y calzado nuevo para los trajes elegante y R.P.D.

- **Base:** 0.71 (en `entregas/claude_0_71/`, sin probar), que incluye de la 0.68 a la 0.70.
- **Versión entregada:** 0.72, en `entregas/claude_0_72/work/TheLastCompiler2D.yyp`.
- **Fecha:** 3 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Cambios pedidos
1. **El ojo izquierdo igual al derecho** (vista de frente, en los tres trajes).
   - **El problema:** en el sprite provisional, el ojo de la izquierda de la pantalla está 1 px más alto y tiene un brillo blanco, mientras que el derecho tiene un brillo gris.
   - **La solución:** el generador copia el ojo derecho (columnas 12-15, filas 13-15) sobre el izquierdo, 6 px a la izquierda.
   - **Alcance:** el sprite provisional no se toca; el cambio está solo en los sprites v2.
2. **Calzado con estilo, en lugar de cuadrados negros:**
   - **Elegante:** zapatos de vestir de cuero oscuro con la punta redondeada, un brillo en la punta y el tacón marcado.
   - **R.P.D.:** botas con la caña por encima del pantalón, cordones claros y una suela gruesa más clara.
   - **Original:** las zapatillas blancas no cambian.

## Corrección encontrada por las pruebas
- **El defecto:** en las vistas laterales, la pierna lejana (más oscura) se dibujaba encima de la cercana. En reposo, con los pies juntos, el zapato de delante quedaba tapado.
- **La solución:** ahora se dibuja primero la pierna lejana y después la cercana, que queda delante.

## Archivos (sobre la 0.71)
- **Tools:**
  - `generar_alan.py`: copia del ojo, función `zapato` con tres estilos (`zapatilla`, `vestir` y `bota`) y orden de las piernas laterales;
  - `test_alan2.py`: ojos iguales de frente y calzado de más de un color en el elegante y el R.P.D.
- **Sprites regenerados:** los 9 `spr_alan2_*`. Los 36 provisionales siguen sin tocar.
- **Juego:** solo la versión, en el menú y en `options_windows.yy`.
- **Documentos:** `docs/ALAN_V2.png` y los GIF.
- **Diff:** `PARCHE_0_72.diff`, sin los PNG.

## Pruebas
- `run_validation.py`: **37 de 37 suites.**

## Qué comprobar en GameMaker
1. **De frente,** en reposo y caminando: los dos ojos iguales.
2. **Con el traje elegante y el R.P.D.,** caminando en las cuatro direcciones: zapatos de vestir y botas, y de lado, el pie de delante bien visible.

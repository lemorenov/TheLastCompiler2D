# Entrega Claude 0.84 — Miedo constante: director de tensión, sustos, latido y la noche que avanza

- **Base:** 0.83, sin probar. Va sobre la 0.81, que el usuario probó el 5 de noviembre de 2026. Incluye la 0.82 y la 0.83.
- **Versión entregada:** 0.84, en `entregas/claude_0_84/work/TheLastCompiler2D.yyp`.
- **Fecha:** 5 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Petición (hoja de ruta acordada)
> Miedo constante: tensión «todo el tiempo», no solo sustos puntuales.

## Qué cambia

### 1. Un director de miedo (`scr_tlc_miedo`, script nuevo)
Vigila la tensión de Alan y, cada cierto tiempo, lanza un susto. Ningún susto hace daño ni cambia la partida; solo inquietan.

- **Cuándo:**
  - el primero llega a los 50 s de juego;
  - después, cada 40 a 75 s;
  - a medida que avanza la historia los sustos se acercan, hasta un 36 % más seguidos al final;
  - al entrar en una room hay al menos 12 s de calma.
- **Dónde no:** salas seguras y refugios (siguen siendo un respiro, como en Resident Evil), combates de jefe, cinemáticas, documentos, hackeos, pausa y menús.
- **Los sustos** (nunca el mismo dos veces seguidas):

  | Susto | Qué pasa |
  |---|---|
  | **Golpes** | tres golpes sordos contra una puerta |
  | **Arrastre** | algo metálico que se arrastra en otra sala |
  | **Gemido** | gemido grave y largo |
  | **Cristal** | un cristal que se rompe lejos |
  | **Chirrido** | una puerta que se abre sola |
  | **Susurro** | aire con sílabas, casi palabras (a partir de la etapa 2) |
  | **Pasos** | cinco pasos que se acercan por detrás, cada vez más fuertes… y se detienen |
  | **Apagón** | los fluorescentes y las lámparas de la planta se apagan de 1,5 a 3 s, con zumbido y chispazo; la linterna titubea |
  | **Linterna** | la linterna parpadea y falla un momento |
  | **Silueta** | ver abajo |

- **La silueta:**
  - aparece a 150-210 px, al **borde del haz de la linterna**, y cruza por delante de Alan;
  - solo se distingue con luz, pero en la oscuridad se ven **sus ojos rojos**;
  - si la iluminas de lleno, se desvanece con un susurro;
  - nunca aparece dentro de un muro ni sin línea de visión.

### 2. Tensión continua
- **Medida de la tensión (0-1):**
  - infectados vivos a menos de 220 px (lo que más pesa);
  - poca salud;
  - oscuridad de la planta;
  - linterna apagada;
  - lo avanzado de la noche.
- **Latido de Alan:** con tensión alta se oye su corazón, más fuerte y más rápido cuanto mayor es.
- **Respiración** entrecortada con menos del 35 % de salud.
- **Viñeta:** los bordes de la pantalla se cierran y laten con la tensión. El rojo de salud baja sigue igual.
- **Ambiente:** el ambiente sonoro sube hasta un 25 % a medida que avanza la historia (en las salas seguras sigue bajo).

### 3. La noche avanza: los pisos que dejaste atrás no se quedan vacíos
Nueve infectados nuevos (`tools/mapas/noche.py`) aparecen en los pasillos de los pisos que Alan ya recorrió, según avanza:

| Planta | Infectados | Aparecen cuando Alan… |
|---|---|---|
| P5 | 2 | tiene la tarjeta de P4 |
| P4 | 2 | tiene el fusible |
| P3 | 2 | tiene el pase de recepción |
| P2 | 2 | ha activado el Primer Compilador o tiene la llave del parqueadero |
| P1 | 1 | ha activado el Primer Compilador o tiene la llave del parqueadero |

- **Volver atrás** (a un refugio, a por munición o a por un secreto) ya no es seguro.
- **Persistencia:** como los demás, una vez muertos siguen muertos y se guardan con la partida.
- **Comprobado en el validador:**
  - patrullan por los pasillos, sobre suelo libre y con la patrulla conectada;
  - nunca en salas seguras;
  - siempre a más de 160 px de cualquier llegada (escaleras, ascensores, puertas entre rooms) y del inicio, para que no te reciban en la puerta.

### 4. Nueve sonidos nuevos
Golpes, arrastre, gemido, cristal, susurro, latido, respiración, zumbido y chirrido.
- Son procedurales, de `tools/generar_sonidos_extra.py`, que conserva el formato del `.yyp`.
- Se reproducen con `tlc_sonido_vol`: volumen propio por susto y regulados por el ajuste de Efectos.

## Archivos (sobre la 0.83)
- **Nuevos:**
  - `work/scripts/scr_tlc_miedo`;
  - `tools/mapas/noche.py`;
  - `tools/test_miedo.cjs`;
  - nueve sonidos `snd_tlc_*`.
- **GML:**
  - `scr_tlc_audio`: `tlc_sonido_vol` y ambiente según la etapa;
  - `scr_tlc_mapa`: apagón en las luces, silueta en el mundo e infectados de la noche;
  - `scr_tlc_hud`: viñeta con tensión;
  - `obj_gestor_partida`: Step y Room Start;
  - `obj_tlc_luz/Draw_64`: la linterna falla y los ojos en la oscuridad;
  - la versión, en el menú y en `options_windows.yy`.
- **Tools:**
  - `generar_sonidos_extra.py`: nueve sonidos;
  - `generar_mapas.py`: `enemigos_tarde` en los datos;
  - `test_mapa_v2.py`: validación de los infectados de la noche;
  - pruebas antiguas al día: `test_audio_headers.py` y `test_audio_assets.py` (28 sonidos), `test_audio.cjs` y `test_fase2.cjs`.
- **Generados:** `scr_tlc_mapa_datos` y las rooms.
- **Diff:** `PARCHE_0_84.diff`, contra la 0.83 y sin los PNG ni los WAV.

## Pruebas
- **`test_miedo.cjs`:** 8 casos sobre el GML real, con primitivas simuladas. Comprueba que:
  - no hay sustos en salas seguras, menús, pausa, paneles, hackeos ni con un jefe;
  - los tiempos son los descritos y los acerca la noche;
  - la tensión responde a cada factor;
  - suenan el latido y la respiración;
  - cada susto funciona;
  - la silueta sale al borde de la luz, se desvanece al iluminarla y nunca entra en un muro;
  - los sustos nunca hacen daño y se congelan con un panel abierto;
  - todo está integrado, incluidos los nueve infectados de la noche.
- **`test_mapa_v2.py`:** **0 errores.**
- **`run_validation.py`** (en una copia temporal): **41 de 41 suites.**

## Qué comprobar en GameMaker
1. **Ritmo:** juega 5-10 minutos en P5/P4. Los sustos deberían llegar cada minuto, más o menos, sin agobiar. Si quieres más o menos, se cambia en `tlc_miedo_intervalo`.
2. **Volumen:** que los sustos suenen lejanos pero claros, y que el latido no tape los pasos de los infectados.
3. **Apagón y silueta:** que el apagón se note y que la silueta y sus ojos se vean al borde de la linterna.
4. **Salas seguras:** que dentro no pase nada.
5. **La noche:** con la tarjeta de P4, sube a P5. Deberían aparecer dos infectados nuevos en sus pasillos.

## Limitación conocida
Los sustos no tienen panorámica izquierda/derecha: se oyen centrados. El volumen ya sugiere la distancia. El sonido posicional de GameMaker se puede añadir cuando lo pruebes en el motor.

# Entrega Claude 0.73 — Hackeos por semestre de la carrera

- **Base:** 0.72 (en `entregas/claude_0_72/`, sin probar), que incluye de la 0.68 a la 0.71.
- **Versión entregada:** 0.73, en `entregas/claude_0_73/work/TheLastCompiler2D.yyp`.
- **Fecha:** 4 de noviembre de 2026 · **Agente:** Claude.
- **GameMaker:** **no ejecutado.**

## Qué cambia para el jugador
1. **Nueva partida → Dificultad → Semestre.**
   - Después de elegir la dificultad aparece la pantalla «NUEVA PARTIDA / SEMESTRE», con los semestres del 1 al 9 (por defecto, el 9).
   - El panel muestra qué materias se suman en ese semestre y cuántas entran en los hackeos (por ejemplo, «13 de 23» en el 5.º).
   - ENTER empieza la partida; ESC vuelve a la dificultad que habías elegido.
2. **Solo salen materias de los semestres 1 a N.** En el semestre 9 salen todas.
3. **La dificultad sigue decidiendo el nivel de la pregunta** (Fácil, Normal, Difícil, Profesional), igual que en la 0.64.
4. **La cabecera del hackeo muestra la materia, el nivel y el semestre** (por ejemplo, «Bases de datos I | Normal | Sem. 4»). Los nombres largos pasan a una segunda línea.
5. **El semestre aparece en el resumen final y en las ranuras de guardado** («… | Normal | Sem. 5 | Salud 80»).

## El banco: 23 materias de la malla, 460 retos
Sigue la misma estructura que en la 0.64: 4 niveles por materia, 5 retos por nivel, y en cada nivel hay preguntas de selección, de ordenar y de escribir.

| Sem. | Materias |
|---|---|
| 1 | Fundamentos de programación |
| 2 | Programación orientada a objetos · Teoría de la administración y la organización I · Fundamentos de economía |
| 3 | Estructuras de datos · Arquitectura de computadores · Sistemas de información |
| 4 | Análisis y diseño de algoritmos · Bases de datos I · Planeación de sistemas de información |
| 5 | Ingeniería de software I · Programación con tecnologías web · Administración financiera |
| 6 | Ingeniería de software II · Sistemas operativos · Sistemas inteligentes computacionales |
| 7 | Auditoría de sistemas I · Fundamentos de redes de datos |
| 8 | Modelos de gestión de TI · Formulación y evaluación de proyectos informáticos · Tendencias en ASI |
| 9 | Arquitectura empresarial · Gerencia de proyectos tecnológicos |

- **11 materias vienen del banco 0.64** con el nombre oficial de la malla (por ejemplo, «Bases de datos» pasa a «Bases de datos I»). Sus preguntas no cambian.
- **10 materias son nuevas, con 200 preguntas escritas para esta entrega:** POO, TAO I, Economía, Arquitectura de computadores, Sistemas de información, Planeación de SI, Administración financiera, Ingeniería de software II, Modelos de gestión de TI y Formulación y evaluación de proyectos.
- **2 materias combinan preguntas del banco anterior con preguntas nuevas:**
  - **Sistemas inteligentes computacionales:** preguntas de Minería de datos más IA (agentes, test de Turing, BFS, A*, algoritmos genéticos, perceptrón, retropropagación, lógica difusa y minimax);
  - **Tendencias en ASI:** preguntas de Nube más IoT, blockchain, MFA, Zero Trust y edge computing.
- **Videojuegos, Minería de datos y Nube quedan fuera de los hackeos** porque no están en la malla. Sus preguntas se conservan en `banco.py`, en la lista `ELECTIVAS`.
- **El listado completo, por semestre, para que lo revise un docente,** está en `BANCO_HACKEOS_0_73.md`. El generador comprueba la forma de las preguntas, pero no que las respuestas sean correctas: eso necesita revisión humana.

## Cómo se elige la materia de cada cerradura
- **Puerta de la oficina de un profesor:** pide la materia del profesor si el semestre la cubre. Si no la cubre, sale otra materia del mismo piso que sí entre en el semestre.
- **Resto de puertas electrónicas:** sale una materia del piso (`TEMAS_SALA`, reorganizado según la malla) que entre en el semestre.
- **Si ninguna materia del piso entra en el semestre** (por ejemplo, en el semestre 1), sale cualquiera permitida. Fundamentos de programación siempre lo está.
- **El reto se guarda con la puerta, como antes:** no cambia durante la partida.
- **Dos puertas de profesor cambian de materia,** porque la suya ya no está en la malla:
  - la 512 de P5 (Zapata) pasa a POO;
  - la 219 de P2 (Duque) pasa a Sistemas inteligentes.

## Guardado
- **Las partidas nuevas guardan `semestre`** (de 1 a 9). Al cargar se valida su valor.
- **Las partidas anteriores a la 0.73,** que no tienen semestre, se cargan como semestre 9.
- **El límite de claves de la bolsa de retos sube de 56 a 120,** porque ahora hay 23 materias × 4 niveles.

## Archivos (sobre la 0.72)
- **Tools:**
  - `hackeos/malla.py` (nuevo): las materias nuevas, la malla con el semestre de cada materia, `TEMAS_SALA` y `ELECTIVAS`;
  - `generar_hackeos.py`: lee `malla.py`, valida 23 materias y los 9 semestres, genera `tlc_banco_semestre()` y `tlc_banco_nombre()`, y tiene la opción nueva `--doc` para escribir el listado;
  - `mapas/p5.py` y `mapas/p2.py`: las puertas 512 y 219.
- **Generados:** `scr_tlc_banco` y `scr_tlc_mapa_datos`.
- **GML:**
  - `scr_generar_hackeo`: `tlc_hack_semestre`, `tlc_hack_tema_permitido`, `tlc_hack_filtrar` y `tlc_hack_elegir_tema`;
  - `scr_tlc_estado`: inicio de las puertas electrónicas;
  - `scr_tlc_supervivencia`: `semestre:9`;
  - `scr_tlc_guardado`: validación, valor por defecto, límite de la bolsa y título de la ranura;
  - `scr_tlc_titulo`: pantalla de semestre;
  - `scr_tlc_interaccion`: cabecera del hackeo;
  - `scr_tlc_diario`: resumen final;
  - `obj_gestor_partida` (Step_1 y Draw_64): el menú nuevo `"semestre"`;
  - la versión, en el menú y en `options_windows.yy`.
- **Pruebas:**
  - `test_hacks.cjs`: 23 materias y 460 retos, el semestre de cada materia, el filtro de los semestres 1 a 9 en todos los pisos, el cambio de materia de las puertas de profesor y las partidas sin semestre;
  - `test_titulo.cjs`: el flujo dificultad → semestre → partida y el dibujo de la pantalla;
  - `test_profesores.cjs`, `test_diario.cjs` y `test_mapa_runtime.cjs`: ajustados a los cambios.
- **Diff:** `PARCHE_0_73.diff` (sin PNG ni WAV). **Ningún sprite cambia.**

## Pruebas
- `run_validation.py` en una copia temporal: **37 de 37 suites** (`docs/VALIDACION_FINAL.json`). Son pruebas del código GML con funciones de GameMaker simuladas; no sustituyen ejecutar el juego.

## Qué comprobar en GameMaker
1. **Nueva partida:**
   - después de la dificultad aparece la pantalla de semestre;
   - W/S recorre los semestres del 1 al 9 y da la vuelta;
   - ESC vuelve a la dificultad;
   - el texto del panel no se sale del recuadro.
2. **Semestre 1:** todas las cerraduras deben ser de Fundamentos de programación, incluidas las de las oficinas de los profesores.
3. **Semestre 5:** solo materias de los semestres 1 a 5. La cabecera muestra «Sem. N» con N ≤ 5.
4. **Semestre 9:** salen materias de todos los semestres. La puerta 512 de P5 pide POO y la 219 de P2, Sistemas inteligentes.
5. **Guarda, cierra y carga:** la ranura muestra «Sem. N» y las cerraduras conservan su reto.
6. **Carga una partida de la 0.72:** debe cargar como semestre 9.

## Pendiente (siguientes entregas)
- Reescribir todas las notas de la empresa como relato al estilo Resident Evil, con los profesores solo como firma.
- Sistema antibloqueo de hackeos: pendiente de que elijas la opción.
- Paquete de miedo y diversión.

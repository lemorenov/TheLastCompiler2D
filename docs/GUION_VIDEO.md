# Guion del video de la entrega final (máximo 12 minutos)

Video del *Sprint 1 – Incremento funcional* de **The Last Compiler 2D**. Hablan los tres integrantes, cada uno de su bloque, para que la participación se vea equilibrada.

| Integrante | Bloque | Historias |
|---|---|---|
| Leonardo Moreno (L) | Partida y persistencia | HU-01, HU-04, HU-19, HU-25 |
| José David López (J) | Desafíos de programación | HU-11, HU-12, HU-13, HU-15 |
| Manuel José Restrepo (M) | Exploración y amenazas | HU-05, HU-07, HU-17 |

## Antes de grabar

- **GameMaker:** proyecto abierto en la rama `v1.1`, compilado y probado una vez de punta a punta.
- **Una partida guardada en la sala segura del Piso 3**, para no repetir el prólogo durante la demostración. Que no sea la ranura 1, que se usa para probar la migración.
- **Jira abierto en tres pestañas:**
  - el backlog;
  - el tablero del sprint;
  - la historia SCRUM-35, con sus subtareas y vínculos.
- **GitHub abierto** en https://github.com/lemorenov/TheLastCompiler2D, con la lista de commits.
- **Una terminal** en la carpeta del repositorio, lista para `py -3.13 tools/run_validation.py`.
- **Grabación:** OBS Studio u otro grabador de pantalla, con el micrófono probado. Graben por bloques y unan los cortes al final.

## Guion

| Tiempo | Quién | Qué se muestra | Qué se dice (idea, no texto literal) |
|---|---|---|---|
| 0:00 – 0:45 | L | Título del juego | Qué es The Last Compiler 2D: survival horror en vista cenital donde las puertas se abren resolviendo desafíos de programación. Para qué asignaturas es y quiénes forman el equipo |
| 0:45 – 2:00 | L | Jira: backlog y épicas | 30 historias en 7 épicas, cada una con el formato «Como…, quiero…, para…», requisito de la ERS, prioridad y puntos |
| 2:00 – 3:15 | J | Jira: sprint | Objetivo del sprint, fechas (30 nov – 18 dic) y 11 historias comprometidas (37 %, 54 puntos) que forman un flujo completo: interfaz → lógica → persistencia. Reparto en tres bloques equilibrados |
| 3:15 – 4:00 | M | Jira: una historia abierta | Criterios de aceptación, 37 subtareas con responsable, horas y fecha, dependencias «bloqueada por» y definición de terminado en el sprint |
| 4:00 – 5:00 | M | Juego: Piso 3 | Nueva partida, movimiento con WASD y colisiones (HU-05). Interacción con E solo dentro del rango (HU-07): un cajón de la oficina |
| 5:00 – 6:30 | J | Juego: un hackeo | La consigna y los controles (HU-11). Mostrar las tres modalidades si es posible: elegir, ordenar y terminal (HU-12). Una respuesta incorrecta rechazada y una correcta aceptada (HU-13). La puerta se abre y sigue abierta (HU-15) |
| 6:30 – 7:30 | M | Juego: infectados | Patrulla, persecución al ver a Alan, escondite y sigilo con Shift (HU-17) |
| 7:30 – 8:45 | L | Juego: sala segura | Guardar en el portátil, cerrar el juego, abrirlo y pulsar «Continuar» (HU-04). Dejarse alcanzar y pulsar **C - Reaparecer**: se conservan llaves y puertas (HU-19) |
| 8:45 – 9:45 | J | Terminal y GitHub | Ejecutar `py -3.13 tools/run_validation.py` (43 de 43 suites). En GitHub: README, ramas, commits que citan `SCRUM-NN` y los commits de cada integrante |
| 9:45 – 10:45 | L | `docs/CIERRE_SPRINT_1.md` y tablero | Resultado: historias y puntos completados, y lo pendiente con su motivo (HU-25: el segundo recorrido) |
| 10:45 – 11:45 | Los tres | Retrospectiva | Cada uno dice una cosa que funcionó y una que mejoraría (sección 6 del cierre) |
| 11:45 – 12:00 | L | Título | Cierre y enlace al repositorio |

## Consejos

- **Cifras:** actualicen las de los minutos 9:45 y 10:45 con el estado real del día en que graben. Si ya se hizo el segundo recorrido, HU-25 pasa a *Finalizado*.
- **Demostración:** no improvisen, ensayen la ruta antes. El primer hackeo está en los cajones de la oficina de Alan (cada uno pide un diagnóstico), y después se guarda en el cuarto de seguridad del Piso 3 (pasos 1 y 2 de `docs/PRUEBA_COMPLETA_v1_1.md`).
- **Si algo falla al grabar:** no lo oculten. Cuenten qué falló y cómo lo registran en Jira; también cuenta como seguimiento.
- **Duración:** si se pasan de 12 minutos, recorten de la demostración del juego, no de Jira ni de GitHub.

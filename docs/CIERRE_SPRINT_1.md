# Cierre del Sprint 1 – Incremento funcional

Proyecto **The Last Compiler 2D**, espacio de Jira *TheLastCompiler2D* (clave `SCRUM`). Estado a **15 de diciembre de 2026**; el sprint termina el 18 de diciembre.

## 1. Datos del sprint

| Campo | Valor |
|---|---|
| Objetivo | Que un jugador pueda iniciar una partida, explorar la torre, abrir las puertas resolviendo desafíos de programación, evadir a los infectados y conservar su progreso al guardar y continuar, en un ejecutable estable y sin conexión |
| Fechas | 30 nov – 18 dic 2026 |
| Equipo | Leonardo Moreno, José David López, Manuel José Restrepo |
| Comprometido | 11 de las 30 historias del Product Backlog (37 %), 54 puntos, 37 subtareas (104 h) |
| Flujo completo | Interfaz (título y hackeos) → lógica (movimiento, interacción, validación, enemigos) → persistencia (guardado JSON con copia `.bak`) |

## 2. Resultado

| Historia | Jira | Puntos | Responsable | Estado |
|---|---|---|---|---|
| HU-01 Iniciar una nueva partida | SCRUM-12 | 3 | Leonardo Moreno | Finalizado |
| HU-04 Guardar y continuar una partida | SCRUM-35 | 8 | Leonardo Moreno | Finalizado |
| HU-05 Mover a Alan por el escenario | SCRUM-13 | 3 | Manuel José Restrepo | Finalizado |
| HU-07 Interactuar con objetos del entorno | SCRUM-15 | 5 | Manuel José Restrepo | Finalizado |
| HU-11 Ver la consigna de un desafío | SCRUM-17 | 3 | José David López | Finalizado |
| HU-12 Resolver desafíos de distintas modalidades | SCRUM-20 | 8 | José David López | Finalizado |
| HU-13 Validar mi solución | SCRUM-18 | 5 | José David López | Finalizado |
| HU-15 Desbloquear el avance al resolver un desafío | SCRUM-21 | 3 | José David López | Finalizado |
| HU-17 Evadir al enemigo que patrulla | SCRUM-22 | 8 | Manuel José Restrepo | Finalizado |
| HU-19 Reaparecer en un punto seguro | SCRUM-24 | 5 | Leonardo Moreno | Finalizado |
| HU-25 Sesión de juego estable | SCRUM-31 | 3 | Leonardo Moreno | Finalizado |

- **Historias completadas:** 11 de 11.
- **Puntos completados:** 54 de 54 (100 %).
- **Subtareas completadas:** 37 de 37 (104 h).

Las dos últimas historias, HU-19 y HU-25, se cerraron el 15 dic tras la prueba en GameMaker de ese día.

Cada historia tiene en Jira un comentario de evidencia con:
- los scripts que la implementan;
- los commits de la rama `v1.1`;
- las suites automáticas que la cubren;
- lo comprobado en GameMaker.

## 3. Evidencias

- **Pruebas automáticas:** 43 de 43 suites aprobadas el 14 y el 15 dic 2026 con `py -3.13 tools/run_validation.py`. Ejecutan el GML real con primitivas simuladas: no sustituyen jugar en GameMaker.
- **Prueba completa en GameMaker (9 dic 2026):** del título al final y vuelta al título, en dos sesiones. Incluyó:
  - guardar y cargar tras cerrar el juego;
  - el hackeo de QA;
  - la muerte y el reintento contra Leo;
  - el carro;
  - el rango final.

- **Segunda prueba en GameMaker (15 dic 2026):** con resultado correcto en todo. Incluyó:
  - el segundo recorrido completo, que cierra HU-25;
  - morir en cada uno de los cinco niveles y reaparecer con C, conservando el avance (HU-19);
  - la decoración y la reja del Piso 2.

  Plan en [`PRUEBA_COMPLETA_v1_1.md`](PRUEBA_COMPLETA_v1_1.md); fallos corregidos en el registro de cambios de [`TECNICO_v1_1.md`](TECNICO_v1_1.md).
- **Commits principales del sprint (rama `v1.1`):**

  | Commit | Contenido |
  |---|---|
  | `0fa8597` | Hackeos con presión |
  | `f3f876b` | Correcciones tras la prueba en GameMaker |
  | `c058800` | Prueba completa: llave de vigilancia y textos |
  | `8c44b81` | Prueba completa hasta el título: reintento corto |
  | `d9d68bb` | Pulido tras la prueba |
  | `ec0dfca` | Decoración |
  | `40ed720` | Reja de la jaula del Piso 2 |
  | `5449aad` | README |
  | `9df9865` | HU-19: reaparecer al morir conservando el avance |

## 4. Lo que queda pendiente

Todas las historias del sprint están en *Finalizado*. Queda lo que no depende del código:

1. **GitHub:** el repositorio está en https://github.com/lemorenov/TheLastCompiler2D desde el 14 dic, con José David y Manuel invitados como colaboradores. Falta que cada integrante haga al menos 3 commits propios citando su clave de Jira.
2. **Video:** grabarlo siguiendo el guion por bloques y tiempos de [`GUION_VIDEO.md`](GUION_VIDEO.md).
3. **Jira:** cerrar el sprint el 18 dic.

**Cómo se resolvió HU-19.** El 14 dic, al morir, Alan volvía a la última partida guardada y perdía lo hecho después, y el criterio 2 pide conservar los objetivos de la sesión. El 15 dic se implementó **C - Reaparecer** (commit `9df9865`): Alan vuelve a la última sala segura con 50 de salud y conserva llaves, puertas, objetos y objetivos. Cargar una ranura sigue disponible.

## 5. Dificultades

- **Jira llegó tarde.** El desarrollo empezó el 22 nov, pero la planificación se registró el 14 dic sobre trabajo ya avanzado. Por eso:
  - los commits anteriores no citan la clave de Jira;
  - el burndown no refleja el avance día a día.
- **Una sola cuenta en el historial.** Hasta ahora todos los commits salen de una misma cuenta, así que la participación de cada integrante no se ve en el historial de git.
- **Pruebas manuales costosas.** Un recorrido completo en GameMaker es largo, y el segundo, que pedía HU-25, dejó esa historia abierta hasta el 15 dic.
- **Las suites no cubren todo.** Las suites simulan GameMaker, así que algunos fallos (textos recortados, cinemáticas repetidas al reintentar) solo aparecieron al jugar.

## 6. Retrospectiva (propuesta para revisar con el equipo)

**Qué funcionó bien**
- El flujo completo interfaz → lógica → persistencia quedó jugable de principio a fin.
- Las 43 suites detectaron regresiones antes de abrir GameMaker.
- Los niveles generados desde `tools/mapas/` permitieron cambiar los planos sin editar rooms a mano.

**Qué mejorar**
- Registrar las historias y subtareas en Jira al empezar el sprint, no al final.
- Citar la clave de Jira en cada commit desde el primer día.
- Repartir los commits entre los integrantes según su bloque.
- Revisar los criterios de aceptación contra el juego antes de dar una historia por hecha. HU-19 parecía terminada y no cumplía el criterio 2 hasta el 15 dic.

**Acciones para el siguiente sprint**
1. Planning con Planning Poker y subtareas creadas el primer día.
2. Cada commit con su `SCRUM-NN`, y cada integrante con commits en su bloque.
3. Un recorrido corto en GameMaker al final de cada semana, además del completo.
4. Revisar con el equipo los criterios de las historias antes de comprometerlas.

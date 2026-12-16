# The Last Compiler 2D

Survival horror en vista cenital con desafíos educativos de programación, hecho en **GameMaker (GML)**. Es un proyecto académico de Administración de Sistemas Informáticos, Universidad Nacional de Colombia, sede Manizales, para dos asignaturas:

- Diseño y Desarrollo de Videojuegos.
- Ingeniería de Software I.

Alan, programador de LabGit, queda atrapado en la torre de la empresa durante un brote. Para escapar baja tres pisos, el lobby y el parqueadero, abriendo puertas electrónicas con **hackeos**: desafíos de programación de las materias de la carrera. Al final se encuentra con su amigo Leo, ya infectado.

**Versión:** rama `v1.1`. La etiqueta `v1.0` y la rama `main` corresponden a la versión anterior, ya congelada.

## Requisitos

- Windows 10 u 11.
- **GameMaker** 2024 o posterior; el proyecto se guardó con el IDE 2026.0.0.16. Hay versión gratuita en gamemaker.io.
- Opcional, solo para las pruebas automáticas y los generadores:
  - Python 3.13 con `pillow`, `numpy` y `scipy`;
  - Node.js 22.

## Instalar y ejecutar

1. Clona el repositorio:
   ```bash
   git clone https://github.com/lemorenov/TheLastCompiler2D.git
   cd TheLastCompiler2D
   git checkout v1.1
   ```
2. Abre GameMaker y elige **Open** → `work/TheLastCompiler2D.yyp`.
3. Elige el destino **Windows** y la configuración **Default**, y pulsa **Run** (F5).

   El juego empieza en el menú de título: **Nueva partida** → dificultad → semestre de los desafíos → prólogo.

No hace falta configurar nada más: el juego no usa cuentas, servidores ni conexión a internet.

- **Partidas guardadas:** se guardan en la carpeta local de GameMaker del juego, `%LOCALAPPDATA%\TheLastCompiler2D\`, en 3 ranuras JSON con copia `.bak`.

### Generar el ejecutable

En GameMaker: destino **Windows** → **Build → Create Executable** → *Package as Zip*.

### Exportar el paquete importable (.yyz)

En GameMaker: **File → Export Project → YYZ**.

## Controles

| Tecla | Acción |
|---|---|
| WASD | Moverse |
| Shift | Sigilo: sin ruido y no activa los sensores |
| Espacio | Correr: hace más ruido |
| Ratón | Apuntar la linterna y el arma; en menús, clic elige y clic derecho vuelve |
| Clic | Atacar |
| E | Interactuar con puertas, notas, cajones y escondites |
| E, Espacio o clic sin parar | Soltarse cuando un infectado te agarra |
| F | Linterna |
| R | Recargar |
| Q | Cambiar de arma |
| 0 | Guardar el arma |
| I | Inventario |
| M | Mapa |
| J | Diario de objetivos |
| H | Ayuda |
| ESC | Cerrar la interfaz o pausar |
| F11 | Pantalla completa |

**En los hackeos** hay tres modalidades:
- **Elegir opción:** teclas 1 a 3 o clic.
- **Ordenar instrucciones.**
- **Escribir en la terminal.**

ENTER valida la respuesta y ESC sale sin cerrar el juego.

## Flujo principal

1. **Inicio:** menú de título → nueva partida o continuar.
2. **Exploración del Piso 3:** se empieza en la oficina de Alan.
3. **Puertas electrónicas:** el hackeo muestra la consigna; al validar una respuesta correcta, la puerta se abre y queda abierta durante toda la partida.
4. **Infectados:** patrullan, ven, oyen y siguen la luz. Se les puede evadir con escondites o con sigilo.
5. **Salas seguras:** se guarda en el portátil de cada una (persistencia en JSON). Al morir, **C** hace reaparecer a Alan en la última sala segura sin perder lo logrado; también se puede cargar la última partida guardada.
6. **Descenso:** Piso 2 → Piso 1 → lobby → parqueadero, con su llave o pase en cada piso.
7. **Final:** encuentro con Leo, final y rango de A a D.

## Estructura del repositorio

| Carpeta | Contenido |
|---|---|
| `work/` | Proyecto de GameMaker: objetos, scripts GML, rooms, sprites y sonidos |
| `tools/` | Generadores en Python (mapas, banco de desafíos, decoración) y pruebas automáticas (Python y JavaScript) |
| `docs/` | Diseño, documentación técnica, plan de pruebas, planos y vistas previas |

**Documentos principales:**

- [`docs/DISENO_v1_1.md`](docs/DISENO_v1_1.md): diseño del juego y planos de los cinco niveles.
- [`docs/TECNICO_v1_1.md`](docs/TECNICO_v1_1.md): arquitectura, generadores, validación y registro de cambios.
- [`docs/PRUEBA_COMPLETA_v1_1.md`](docs/PRUEBA_COMPLETA_v1_1.md): plan de prueba en GameMaker.
- [`docs/DECORACION_v1_1.md`](docs/DECORACION_v1_1.md): decoración sala por sala.

**Recursos generados:** no se editan a mano. Los niveles se definen en `tools/mapas/` y se regeneran con:

```bash
py -3.13 tools/generar_mapas.py
```

Cierra GameMaker antes de regenerar.

**Aviso:** no ejecutes `tools/generate_audio.py`, porque reescribe el `.yyp` en un formato antiguo.

## Pruebas automáticas

```bash
py -3.13 tools/run_validation.py
```

Son 43 suites. Comprueban:
- la lógica del juego, ejecutando el GML real con funciones simuladas;
- los mapas: alcance, llaves, puertas y patrullas;
- el banco de 460 desafíos;
- los recursos.

**No sustituyen jugar en GameMaker:** cada cambio se prueba además en el motor, siguiendo `docs/PRUEBA_COMPLETA_v1_1.md`.

## Gestión del proyecto

- **Jira:** espacio *TheLastCompiler2D* (clave `SCRUM`), con el Product Backlog (HU-01 a HU-30) y el *Sprint 1 – Incremento funcional* (30 nov – 18 dic 2026).
- **Commits:** los mensajes citan la clave de Jira cuando corresponde (por ejemplo, `SCRUM-35`).
- **Cierre del sprint:** [`docs/CIERRE_SPRINT_1.md`](docs/CIERRE_SPRINT_1.md), con el resumen y la retrospectiva.
- **Desafíos de programación:** [`docs/DESAFIOS.md`](docs/DESAFIOS.md) (José David López).
- **Exploración y amenazas:** [`docs/EXPLORACION_Y_AMENAZAS.md`](docs/EXPLORACION_Y_AMENAZAS.md) (Manuel José Restrepo).
- **Video:** guion en [`docs/GUION_VIDEO.md`](docs/GUION_VIDEO.md).

### Definición de terminado

Una historia está terminada cuando:

1. está implementada e integrada en la rama `v1.1`;
2. su código está en el repositorio;
3. cumple sus criterios de aceptación;
4. pasan las 43 suites de validación y la prueba en GameMaker;
5. se puede demostrar en el juego;
6. la documentación está al día;
7. tiene su evidencia comentada en Jira y está en *Finalizado*.

## Créditos

- **Equipo:**

  | Integrante | Bloque del Sprint 1 |
  |---|---|
  | Leonardo Moreno | Partida y persistencia (HU-01, HU-04, HU-19, HU-25) |
  | José David López | Desafíos de programación (HU-11, HU-12, HU-13, HU-15) |
  | Manuel José Restrepo | Exploración y amenazas (HU-05, HU-07, HU-17) |

- **Programación y herramientas:** desarrolladas con asistencia de IA (Claude, de Anthropic).
- **Paquetes gráficos:** comprados y adaptados al estilo del juego; las láminas originales no se incluyen. Falta confirmar que la licencia de cada paquete permite distribuirlo dentro del juego.
- **Sonidos:** procedurales, generados por las herramientas del proyecto, más una grabación de lluvia del autor.

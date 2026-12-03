# The Last Compiler 2D — Versión 1.0

Survival horror en vista cenital, con retos educativos de programación (hackeos), hecho en **GameMaker / GML**. Proyecto académico de Administración de Sistemas Informáticos, Universidad Nacional de Colombia, sede Manizales:
- Diseño y Desarrollo de Videojuegos.
- Ingeniería de Software I.

**Estado:** versión 1.0, **congelada**. Es la entrega 0.85, probada por su autor en GameMaker el 7 de noviembre de 2026. La versión 2 se desarrolla en un proyecto aparte; esta carpeta no se modifica.

**Rama `v1.1` (en desarrollo, diciembre de 2026):** la etiqueta `v1.0` y la rama `main` siguen congeladas. En la rama `v1.1` el juego pasa a una **torre de 3 pisos, lobby y parqueadero**, con más tensión (amenaza, escasez, vista de sala, barricadas), tormenta con lluvia real y un ambiente propio por nivel. Diseño: `docs/DISENO_v1_1.md`. Técnico: `docs/TECNICO_v1_1.md`. Prueba completa pendiente: `docs/PRUEBA_COMPLETA_v1_1.md`. En la v1.1 Alan baja **tres pisos** y el brote empieza en el laboratorio de I+D del Piso 1.

## La historia
5 de noviembre, 06:58.
1. **La mañana:** Alan se despide de Sofía y conduce a LabGit entre noticias de una fiebre extraña. En el lobby le presta su carro a su mejor amigo, Leo.
2. **El simulacro:** a las 11:00, un simulacro de evacuación encubre algo peor. La ventilación de P2 se abre sin filtros y el tejido del **Proyecto R.P.D.** se escapa.
3. **El brote:** a las 15:00 el edificio se sella. Alan debe bajar cinco pisos hackeando puertas con lo que aprendió en la carrera. Sobrevive a los infectados y descubre qué hizo el director.
4. **Leo:** al final enfrenta a Leo, ya transformado, junto a su propio carro.
5. **El regreso:** vuelve con Sofía.

## Cómo abrirlo
1. **Requisitos:** GameMaker (IDE 2024 o posterior, runtime correspondiente).
2. **Proyecto:** abrir `work/TheLastCompiler2D.yyp`.
3. **Ejecutar:** F5. El juego empieza en `rm_inicio`.

### Generar el ejecutable
En GameMaker, elige el destino **Windows** y pulsa **Build > Create Executable**: *Package as Zip* o *Installer*.

### Exportar un paquete importable (.yyz)
Pasos en GameMaker:
1. Abre el proyecto.
2. Ve a **File > Export Project > YYZ**.
3. Guarda el archivo como `TheLastCompiler2D_v1.0.yyz`.

## Controles
| Tecla | Acción |
|---|---|
| WASD | moverse (Shift: sigilo; Espacio: correr, hace ruido) |
| Ratón | apuntar la linterna y el ataque; en menús e interfaz: pasar por encima resalta, clic elige, clic derecho vuelve |
| F | encender o apagar la linterna |
| Clic | atacar |
| R | recargar |
| Q | cambiar de arma |
| 0 | guardar el arma |
| 1 / 2 / 3 / 5 | cuchillo, pistola, escopeta, Magnum (el MP5 sale de la campaña; el AK queda como extra tras el final) |
| E, Espacio o clic sin parar | soltarse cuando un infectado te agarra |
| E | interactuar; entrar o salir de un escondite |
| I | inventario (Q/E: objetos, archivos, mapa) |
| O | ordenar el inventario |
| M | mapa |
| J | diario |
| H | ayuda |
| ESC | cerrar la interfaz o pausar (en pausa, A: audio) |

En los documentos: A/D o las flechas pasan página; ENTER avanza.

## Qué tiene
- **Campaña completa:**
  - prólogo con elecciones;
  - cinco pisos, el despacho del director y el sótano;
  - dos jefes (Leo y el director, opcional) con cinemática;
  - epílogo con variantes.
- **Hackeos por semestre:** 23 materias de la malla de ASI, 460 retos en tres modalidades:
  - elegir opción;
  - ordenar instrucciones;
  - escribir en terminal.

  Llevan ayuda escalonada, un REPASO de los ya resueltos y un kit de puenteo.
- **Supervivencia:**
  - inventario, munición escasa, escondites y salas seguras con guardado manual;
  - dificultades;
  - enemigos que ven, oyen y reaccionan a la luz.
- **Miedo constante:** director de tensión con sustos, latido, apagones y una silueta. Los pisos que dejas atrás se repueblan.
- **Notas estilo survival horror:** 12 soportes, páginas, y el diario de Tomás.
- **Secretos:** 14 profesores con fragmentos del Compendio, figuras Momo, 12 salas secretas, un fantasma y trajes desbloqueables.

## Estructura
| Carpeta | Contenido |
|---|---|
| `work/` | proyecto de GameMaker (objetos, scripts, rooms, sprites y sonidos) |
| `tools/` | herramientas en Python que generan recursos y pruebas automáticas (JavaScript y Python) |
| `docs/` | vistas previas, diseño del mapa, bitácora y `historial/` (cambios de cada versión, de la 0.60 a la 0.85) |

### Recursos generados (no se editan a mano)
| Recurso | Herramienta |
|---|---|
| mapas y rooms | `tools/generar_mapas.py`, desde `tools/mapas/*.py` |
| banco de hackeos | `tools/generar_hackeos.py`, desde `tools/hackeos/malla.py` |
| objetos adaptados y texturas | `tools/adaptar_referencias.py` y `tools/generar_texturas.py`; necesitan las láminas originales, que no van en el proyecto |
| documentos | `tools/generar_documentos.py` |
| sonidos nuevos | `tools/generar_sonidos_extra.py` |

**Aviso:** no ejecutes `tools/generate_audio.py` sobre el proyecto. Reescribe el `.yyp` en un formato antiguo.

### Pruebas automáticas
```bash
python tools/run_validation.py
```
Pasan 41 suites. Comprueban la lógica del juego (GML real con funciones simuladas), los mapas y los recursos. **No sustituyen jugar en GameMaker.**

## Créditos
- **Diseño, dirección y pruebas:** Leonardo.
- **Programación y herramientas:** desarrollado con asistencia de IA (Claude, de Anthropic).
- **Paquetes gráficos:** los compró el autor y se adaptaron al estilo del juego (paleta, contorno, desgaste). Las láminas originales no se incluyen.
  > **Pendiente:** confirmar que la licencia de cada paquete permite modificarlo y distribuirlo dentro de un juego, y anotar aquí sus autores.
- **Sonidos:** procedurales, generados por las herramientas del proyecto.

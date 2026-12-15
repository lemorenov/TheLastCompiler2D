# The Last Compiler 2D — Documento de diseño de la versión 1.1

Survival horror en vista cenital con retos educativos de programación (hackeos), hecho en GameMaker / GML.
Proyecto académico de Administración de Sistemas Informáticos (Universidad Nacional de Colombia, sede Manizales):
Diseño y Desarrollo de Videojuegos e Ingeniería de Software I.

- **Rama:** `v1.1` del repositorio `TheLastCompiler2D_v1` (la etiqueta `v1.0` y la rama `main` quedan como la entrega
  0.85, congelada).
- **Estado (3 de diciembre de 2026):** la campaña completa está construida sobre la torre de 3 pisos. Cada nivel se
  probó por separado en GameMaker durante su desarrollo; falta la prueba completa de principio a fin
  (`docs/PRUEBA_COMPLETA_v1_1.md`).
- **Detalle técnico:** `docs/TECNICO_v1_1.md`.

## 1. Qué cambia respecto a la v1.0

La auditoría del 22 de noviembre (`docs/AUDITORIA_v1_2026-11-22.md`) concluyó que la v1.0 era demasiado grande,
demasiado generosa y poco tensa. La v1.1 responde así:

| Área | v1.0 | v1.1 |
|---|---|---|
| Edificio | 5 pisos, lobby y sótano, salas de 128 × 58 baldosas | **3 pisos, lobby y parqueadero** sobre un mismo casco de 61 × 49 |
| Distribución | Plantilla común en todos los pisos | Plano del usuario para el Piso 3; **cada nivel con distribución propia** |
| Amenaza | Infectados lentos, mucha munición | Persiguen casi tan rápido como Alan camina; arremetida, agarre y **escasez** |
| Lectura del espacio | Todo visible | **Vista de sala**: al entrar en una habitación solo se ve esa habitación |
| Ambiente | Música y efectos | **Tormenta** (lluvia real grabada, truenos y relámpagos) y una regla sensorial por piso |
| Recorrido | Pasillos libres | **Barricadas** que cortan o estrechan pasillos |
| Pantalla | 640 × 352 | Ventana de 1152 × 648, **pantalla completa** (F11) y **ratón** en toda la interfaz |

## 2. Historia

5 de noviembre, 06:58. Alan se despide de Sofía, conduce a LabGit entre noticias de una fiebre extraña y en el lobby
le presta su carro a su mejor amigo, Leo. A las 11:00 un simulacro de evacuación encubre algo peor: en el laboratorio de
I+D del Piso 1 se abre la ventilación y se escapa el tejido del **Proyecto R.P.D.** A las 15:00 el edificio se sella.

Alan está en su oficina del **Piso 3**. Tiene que bajar piso a piso hackeando puertas con lo que aprendió en la carrera,
encajar tres módulos en el monumento al Primer Compilador del lobby, bajar al parqueadero, enfrentarse a Leo ya
transformado junto a su propio carro y volver con Sofía.

Personajes: **Alan** (protagonista), **Sofía** (su esposa), **Leo** (su mejor amigo y jefe final), el **director**
(encuentro opcional) y Tomás, técnico de I+D, cuyo diario en cuatro partes cuenta el origen del brote.

## 3. Controles

| Acción | Tecla |
|---|---|
| Moverse | WASD |
| Apuntar la linterna y el arma | Ratón |
| Sigilo (sin ruido, no enciende los sensores) | Shift |
| Correr (más ruido) | Espacio |
| Interactuar, soltarse de un agarre | E (o clic) |
| Linterna | F |
| Mapa / diario | M / J |
| Pantalla completa | F11 (también en Opciones) |

## 4. Ruta principal

| Etapa | Objetivo en pantalla | Dónde |
|---|---|---|
| 0 | Encuentra las escaleras de emergencia | Piso 3 |
| 1 | Recupera la tarjeta de mantenimiento | Piso 2 |
| 2 | Busca la llave de la zona de estudio | Piso 1 |
| 3 | Busca el pase de recepción | Piso 1 |
| 4 | Activa el Primer Compilador | Lobby |
| 5 | Encuentra a Leo | Parqueadero |
| 6 | Regresa al carro | Parqueadero |
| 7 | De vuelta con Sofía | Final |

Las escaleras de emergencia (ala oeste) son el único camino entre pisos: los ascensores no tienen energía. Para bajar
del Piso 2 hace falta la tarjeta; del Piso 1 al lobby, el pase; del lobby al parqueadero, los tres módulos.

## 5. Los cinco niveles

Todos comparten el casco del plano del Piso 3 que aportó el usuario: el contorno, el núcleo de los dos ascensores, las
escaleras de emergencia y el cuarto de seguridad en el mismo sitio. Por dentro, cada nivel tiene su distribución, su
regla y su paleta. Los planos se generan desde los datos del juego (`python tools/vista_plano_piso.py rm_piso3`).

### 5.1 Piso 3 — Dirección y desarrollo (`rm_piso3`)

![Piso 3](planos_v5/PLANO_RM_PISO3.png)

- **Identidad:** el plano original del usuario, reproducido baldosa a baldosa: oficinas a los lados, sala de juntas y
  presidencia al norte, la plaza de los ascensores con el logo de LabGit y una **terraza al aire libre** al sur.
- **Regla:** apagón total. Solo la linterna, los apliques que chisporrotean de vez en cuando y dos pilotos rojos. En la
  terraza la lluvia suena tal cual; dentro, apagada tras los cristales.
- **Recorrido:** la oficina de Alan (cajones con linterna, cuchillo y llave del archivo), el cuarto de seguridad
  (oficina D) y las escaleras del ala oeste. En la presidencia (hackeo de fundamentos) está el **módulo RED**, uno de
  los tres del monumento; en el archivo, la llave de Vigilancia del lobby. Opcional: el despacho del director (con la
  llave { } que se encuentra en el lobby, así que obliga a volver arriba).
- **Contenido:** 5 infectados (+2 de noche), 4 profesores, 6 figuras Momo, 4 barricadas.

### 5.2 Piso 2 — Infraestructura y archivo (`rm_piso2`)

![Piso 2](planos_v5/PLANO_RM_PISO2.png)

- **Identidad:** planta técnica. Pasillo de mantenimiento con salas pequeñas al oeste (NOC, cuadro eléctrico,
  administrador, baterías), archivo general en zigzag, telecomunicaciones, centro de respaldo y, bajo los ascensores,
  la **jaula de racks**: una malla que deja ver el interior y solo se abre por su reja.
- **Regla:** el zumbido de los servidores tapa tus pasos… y los de ellos.
- **Puzle:** taller (llave #) → almacén (llave del archivo) → archivo (fusible) → cuadro eléctrico (energía) → la reja
  se desbloquea → módulo DATOS y tarjeta → escaleras.
- **Contenido:** 9 infectados (+2 de noche), 4 profesores, 4 Momo, 3 barricadas. Luz: LED azules de los racks.

### 5.3 Piso 1 — Desarrollo de software (`rm_piso1`)

![Piso 1](planos_v5/PLANO_RM_PISO1.png)

- **Identidad:** la planta de los equipos. Open space de una pieza, zona de estudio con seis cubículos, auditorio,
  cafetería que corta el pasillo central, mesa de ayuda, sala de descanso y el laboratorio de I+D donde empezó todo.
  El usuario descartó la temática de hospital y el tejido verde: es una oficina de software.
- **Regla:** sensores de presencia. Caminar enciende las luces (con un clic) y los infectados te ven desde más lejos;
  con sigilo no se encienden; quieto, la sala vuelve a quedar a oscuras.
- **Puzle:** ticket de la mesa de ayuda → sala de QA (hackeo, llave de la zona de estudio) → cubículo 5 (pase) →
  open space (módulo LÓGICA) → escaleras al lobby.
- **Contenido:** 9 infectados (+2 de noche), 3 profesores, 6 Momo, 4 barricadas.

### 5.4 Lobby — Planta baja (`rm_lobby`)

![Lobby](planos_v5/PLANO_RM_LOBBY.png)

- **Identidad:** atrio abierto con el monumento al Primer Compilador y la **fachada de vidrio** al sur, con las
  puertas principales cerradas; salas de servicio al norte; Vigilancia en el cuarto de seguridad; dos salas secretas.
- **Regla:** los relámpagos entran por la fachada e iluminan el atrio: lo ves todo y ellos a ti. Junto al cristal la
  lluvia se oye más fuerte. Los infectados del lobby son lentos (70 %), pero muchos. Sin sala segura.
- **Puzle:** encajar los tres módulos en el monumento abre el acceso de mantenimiento de su base. Vigilancia (llave
  del Piso 3) muestra qué módulo falta. En el auditorio está la llave { } del despacho del director.
- **Contenido:** 13 infectados (+1 de noche), 3 profesores, 2 Momo, 4 barricadas, el Compendio de los profesores.

### 5.5 Parqueadero — Sótano (`rm_sotano`)

![Parqueadero](planos_v5/PLANO_RM_SOTANO.png)

- **Identidad:** hecho a partir de un plano de estacionamiento que aportó el usuario: plazas numeradas en batería,
  carril perimetral, isla central alrededor de los ascensores y rampas de salida e ingreso a la calle, cerradas.
  Debajo de la fila sur: la sala técnica (llegada desde el monumento), bombas, la garita (última sala segura) y el
  garaje secreto del director. La escalera de emergencia está soldada.
- **Regla:** oscuridad total. Solo la linterna, los faros del carro y el fuego de los bidones. Los pasos hacen eco y
  se oye un goteo.
- **Final:** Leo espera en el carril norte, junto a la **plaza 17** con el carro de Alan. Cinemática, combate, las
  llaves que suelta y la salida en el carro.
- **Contenido:** 6 infectados y Leo, 1 Momo, 2 barreras de hormigón.

## 6. Sistemas de juego

- **Amenaza:** Alan camina a 1,7; con sigilo, 0,9; corriendo, 2,6 (sus pasos se oyen de lejos). Los infectados
  persiguen a 1,15-1,8 según la dificultad, se lanzan a pocos pasos y agarran: se suelta pulsando E sin parar.
  Tres sentidos: vista, oído y luz (algunos siguen la linterna).
- **Escasez:** munición por piso para un 80-140 % de sus infectados; una cura por sitio. Sin MP5 ni AK en la campaña.
- **Vista de sala:** al entrar en una habitación solo se ve esa habitación, con un fundido corto. Pasillos, la plaza,
  el atrio y el parqueadero son zonas abiertas.
- **Barricadas:** cortan pasillos (hay que dar un rodeo) o los estrechan a una baldosa (cuellos de botella).
- **Salas seguras:** guardado manual, baúl y sofá. Una por piso y la garita del parqueadero.
- **Noche:** al avanzar la historia aparecen infectados en los pisos que Alan ya dejó atrás.
- **Miedo constante:** sustos sin daño, latido, respiración, apagones y siluetas; uno de cada cuatro sustos trae un
  infectado de verdad.

### Leo antes del final

Cuando Alan llega al Piso 2, Leo ya está transformado en el parqueadero; antes sigue vivo. Por eso se le ve así:

| Dónde | Qué pasa |
|---|---|
| Piso 3 | Al salir de la oficina, un mensaje suyo en el móvil: baja con las llaves y no se siente bien |
| Piso 2 | Las cámaras del NOC: se transforma junto a la plaza 17 (15:52) |
| Piso 1 | Su pañuelo ensangrentado en la escalera y un grito que sube por el hueco del ascensor |
| Lobby | La cámara 17 de Vigilancia: rodea el carro y mira a la cámara; al activar el monumento, un gruñido desde abajo |
| Parqueadero | El encuentro final |

## 7. Contenido educativo

- **Hackeos:** 460 retos de las 23 materias de la malla de Administración de Sistemas Informáticos, en tres
  modalidades (elegir, ordenar y escribir en la terminal). Al empezar se elige el semestre y solo salen materias hasta
  ese semestre.
- **Por piso:** cada puerta electrónica pide una materia de su piso; las oficinas de los 14 profesores piden la suya.
- **Antibloqueo:** ayuda escalonada, pregunta simplificada al tercer fallo, repaso en ARCHIVOS y kit de puenteo.
- **Compendio:** con las notas de los 14 profesores se abre la sala de profesores del lobby.
- **Hackeos con presión** (vista previa: `docs/PRESION_VISTA_PREVIA.png`): en tres puertas (NOC del Piso 2, sala de QA
  del Piso 1 y sala de clientes del lobby) un infectado se acerca por el pasillo mientras se resuelve el reto. El reloj
  arranca al iniciar el diagnóstico: 60, 45, 35 o 30 s según la dificultad; cada error quita 5 s. Si se acaba, el
  infectado aparece a la espalda de Alan; si acierta a tiempo, la puerta se abre y hay tiempo de entrar y cerrarla.

## 8. Coleccionables y premios

| Qué | Cuántos | Premio |
|---|---|---|
| Figuras Momo | 20 (todas alcanzables) | Armadura en Extras al reunirlas todas |
| Salas secretas | 4 | Contador en el diario y el mapa |
| Expedientes secretos | 6 | Historia del Proyecto R.P.D. |
| Notas de profesores | 14 | El Compendio (solución de las cerraduras) |
| Director (opcional) | 1 | AK y traje elegante en Extras |

### Rango del final

Al terminar, la pantalla final muestra el resumen de la partida y un rango (vista previa: `docs/RANGO_VISTA_PREVIA.png`).
De 100 puntos: hackeos 40 (sin ayuda entero, con pistas la mitad, con kit nada), tiempo 25 (menos de 1 h: 25; 1 h 30:
15; 2 h: 8), guardados 15 (hasta 5: 15; hasta 10: 8) y colección 20 (secretas, expedientes, Momo y profesores).
A desde 80 («Ingeniero de sistemas»), B desde 60 («Desarrollador senior»), C desde 40 («Practicante»); si no, D
(«Sobreviviente»). El mejor queda en el perfil y se ve en Extras. Las muertes no cuentan.

**Al morir** (HU-19, desde el 15 de diciembre) se puede elegir:

- **C - Reaparecer:** Alan vuelve a la última sala segura en la que entró (o a su oficina del Piso 3 si aún no
  llegó a ninguna) con 50 de salud. Conserva todo lo logrado en la sesión: llaves, puertas abiertas, objetos y
  objetivos. Los jefes vuelven con salud completa al entrar de nuevo.
- **Cargar una ranura:** la última partida guardada, como antes.
- **Nueva partida** o **título**.

## 9. Decisiones del usuario (noviembre-diciembre de 2026)

- Reducir la torre a 3 pisos, lobby y parqueadero, todos sobre el plano de su Piso 3, **cada piso distinto** al anterior.
- El Piso 3, **fiel** a su plano. Lámparas apagadas que parpadean. Oficinas vacías: la decoración se rehará.
- Lluvia: solo su grabación real (sin lluvia procedural).
- Piso 2: archivo y sala de servidores más pequeños; la sala de servidores como **jaula de racks**.
- Piso 1: **oficina de software**, no hospital; sin tejido verde; los cubículos de estudio en lugar de la cuarentena.
- Parqueadero: con su plano de estacionamiento como referencia.
- Barricadas en los cinco niveles para que el recorrido no sea tan libre.

## 10. Pendiente

- Prueba completa de principio a fin en GameMaker (`docs/PRUEBA_COMPLETA_v1_1.md`).
- Nueva decoración de los pisos (están vacíos a propósito).
- Sprites definitivos de los personajes (los de la 0.57 siguen siendo provisionales).

# Auditoría de The Last Compiler 2D v1 (22 de noviembre de 2026)

Base: rama `main`, etiqueta `v1.0` (entrega 0.85). Objetivo: un juego **divertido**, que dé **mucho miedo** y con un
**ambiente coherente**; además, **pantalla como la v2**, **uso del ratón** en toda la interfaz, **iluminación y
estilo de salas de la v2**, **animaciones** de personajes y entorno y una **decoración** que tenga sentido
(secciones 7 a 10).

> **Cómo se hizo:** leyendo el código y los datos de los mapas (`scr_tlc_mapa_datos`, enemigos, armas, objetos y
> guion). **No se jugó en GameMaker en esta sesión** (la herramienta de capturas quedó bloqueada). Las cifras salen
> del código; las sensaciones del jugador hay que confirmarlas jugando.

## 1. Diagnóstico: por qué no se siente interesante

El juego tiene muchos sistemas, pero **casi ninguno pone a Alan en peligro de verdad**. Sin peligro no hay miedo, y
sin miedo los hackeos y la exploración se vuelven un trámite.

| # | Problema | Dato del código | Efecto en el jugador |
|---|----------|-----------------|----------------------|
| 1 | **Los infectados no pueden alcanzar a Alan** | Alan camina a **2,5** px/fotograma (`obj_alan`, `move_speed`). Los infectados, a **0,65-1,05** según la dificultad (0,85 en Normal) y al 65 % mientras patrullan (`obj_infectado/Step`). | Alan es **3 veces más rápido**: basta caminar para escapar. Nunca hay persecución tensa. |
| 2 | **Sobra munición y curación** | En los mapas hay unas **520 balas**: 232 de pistola, 144 de MP5, 90 de AK, 27 de Magnum y 24 cartuchos. A eso se suman **30 curas y 8 botiquines**. Hay unos 50 infectados de 66 de vida en Normal: dos tiros de pistola cada uno. | Es un juego de acción. No hay que decidir si pelear o huir, ni cuidar recursos. |
| 3 | **Demasiadas armas** | Seis armas: cuchillo, pistola, escopeta, MP5, Magnum y AK. | Con un fusil automático en la mano, nada da miedo. |
| 4 | **Pisos enormes, vacíos y repetidos** | Cinco pisos de 2048 × 928 px con 21 a 25 salas cada uno y **solo 7 infectados por piso** (más 2 que aparecen después). Todos los pisos usan la misma plantilla: pasillo norte y sur, ascensores arriba al centro y escalera de servicio. | Mucho caminar por salas sin nada. Los pisos se confunden entre sí. |
| 5 | **Sustos sin consecuencia** | `scr_tlc_miedo` lanza un susto cada 40-75 s (golpes, sombra, apagón, pasos). Ninguno hace daño. | El jugador aprende en 10 minutos que los ruidos «no son nada» y deja de asustarse. |
| 6 | **Sangre en todas partes desde el inicio** | Vista de P5 (`docs/VISTA_rm_p5.png`): charcos y salpicaduras en casi todas las salas. | El ojo se acostumbra. La sangre deja de contar qué pasó en cada sitio. |
| 7 | **Prólogo y final contados, no jugados** | `scr_tlc_prologo`: diapositivas de texto con hora y un narrador «Sistema» («Se sientan juntos. Sofía le roba la mitad de la tostada…»). | El jugador lee en vez de vivir la mañana. Sofía y Leo importan poco cuando llega el final. |
| 8 | **Exceso de lectura** | Unas **58 notas** en los pisos, más 14 profesores, el Compendio, el diario de Tomás y los expedientes. | Interrumpe el ritmo. Las notas importantes se pierden entre las de relleno. |
| 9 | **Enemigos que «avisan» lo que son** | Los tipos de oído y de luz llevan un circulito o rayitas sobre la cabeza (`obj_infectado/Draw`). Todos usan el mismo sprite. | Rompe la inmersión: el jugador lee un icono en vez de observar al enemigo. |
| 10 | **Tono mezclado** | Hay 19 figuras Momo, expedientes de Battle City, trajes desbloqueables y el uniforme R.P.D. | En un juego de terror, los guiños rompen la atmósfera si están a la vista durante la campaña. |
| 11 | **Restos de versiones viejas** | Tras el prólogo el juego va a `rm_p5`, pero el proyecto conserva **21 salas antiguas** sin acceso (`rm_oficina_alan`, `rm_security`, `rm_cafeteria`, `rm_cuarentena`…). También conserva su código: `scr_tlc_fase2`, las ramas de `tlc_cambiar_room` con `fusible_p2` y `pase_recepcion`, y el diario de salas viejas. | Riesgo de errores, guardados raros y confusión al seguir desarrollando. |
| 12 | **Pantalla pequeña y solo teclado en la interfaz** | Ventana de 640 × 352 con vista de 320 × 176 (2×); interfaz de 640 × 352. El ratón solo apunta y dispara: el menú, la pausa, el inventario, el baúl, los hackeos, los documentos y las elecciones son solo de teclado (108 `keyboard_check_pressed`, ningún clic en la interfaz). | Se ve pequeño en monitores actuales. Quien juega con ratón no puede usar los menús. |

## 2. Qué quitar

1. **Las 21 salas antiguas y su código** (`scr_tlc_fase2` y las ramas de salas viejas en `scr_tlc_mundo`,
   `scr_tlc_guardado` y `scr_tlc_diario`). Antes, buscar referencias y comprobar que una partida completa no las toca.
2. **El AK y el MP5.** Quedan cuchillo, pistola, escopeta y Magnum; la Magnum como premio raro, por ejemplo del
   director o de una sala secreta.
3. **Unas dos tercios de la munición y de las curas** (detalle en la sección 4).
4. **Los iconos sobre la cabeza de los infectados.** Cada tipo se reconoce por cómo se ve y cómo se mueve (sección 5).
5. **Notas de relleno:** dejar 2-4 por piso, cortas y que sirvan para algo (una clave, una ruta, un peligro).
6. **Momo, Battle City y trajes durante la campaña:** pasarlos a Extras tras el final (no se borran: se desbloquean).

## 3. Qué corregir

1. **Velocidades.** Alan caminando 1,6; con Shift 0,9 (sigilo); corriendo (nueva tecla, hace ruido) 2,3. Infectados:
   0,9 patrullando, 1,5 persiguiendo y una arremetida corta de 2,6 cuando están a menos de 40 px. Así se puede huir,
   pero corriendo y haciendo ruido.
2. **El daño y la invulnerabilidad.** Hoy son 14 de daño con 1 s de invulnerabilidad. Propuesta: 25 por mordisco y
   un agarre de 1 s en el que el infectado sujeta a Alan; se suelta pulsando E repetidas veces o con el cuchillo.
3. **Los sustos del «director de miedo»:** que algunos sean reales. Por ejemplo:
   - un golpe en una puerta que, a veces, deja salir a un infectado;
   - pasos que acaban en uno que aparece en la siguiente sala;
   - un apagón que hace salir a uno que caza por el oído.

   Si 1 de cada 4 sustos tiene consecuencia, los otros 3 vuelven a dar miedo.
4. **La sangre:** limpiar la mayoría y dejarla solo donde cuenta algo (el rastro de alguien herido hacia un escondite,
   la sala donde empezó el brote en P2). En la v2 esto ya funciona así.
5. **Coherencia de la luz:** si el edificio se queda sin energía a las 15:00, nada de monitores ni fluorescentes
   normales; solo emergencia roja, linterna y alguna sala con generador (las salas seguras, con motivo).

## 4. Qué mejorar

1. **Escasez real.** Calcular la munición de cada piso a partir de sus enemigos: más o menos el 60 % de lo que haría
   falta para matarlos a todos con pistola. El resto se resuelve esquivando, escondiéndose o hackeando. Ejemplo para
   P5 con 9 infectados (18 tiros): unas 10-12 balas, 1 cura y un botiquín escondido.
2. **Pisos más pequeños y distintos.** Cerrar con escombros o puertas selladas la mitad de las salas de cada piso, y
   que cada piso tenga una identidad y una regla propia:
   - **P5 desarrollo:** apagón total, solo linterna. El primer contacto.
   - **P4 infraestructura:** ruido de servidores que tapa tus pasos y los de ellos.
   - **P3 archivo:** estanterías como laberinto y un acechador que sigue a Alan entre ellas.
   - **P2 I+D y servicio médico:** el origen del brote, la cuarentena y el tejido R.P.D. Lo más perturbador.
   - **P1 vestíbulo:** amplio y abierto, con muchos lentos. Hay que cruzarlo sin correr.
   - **Sótano:** oscuridad total y Leo.
3. **Tipos de infectado que se notan sin iconos:**
   - **Ciego:** ojos lechosos y cabeza ladeada; reacciona al ruido.
   - **Fotosensible:** se tapa la cara con el brazo; huye de la linterna o la ataca.
   - **Rastrero:** sin piernas, va por el suelo y se esconde bajo los escritorios.
   - **Corredor:** raro, uno por piso, rápido. Hay que esconderse.
   - **Encerrado:** golpea una puerta y se oye antes de verlo.
4. **Un perseguidor** (como el señor X de RE2, pero con dibujo y nombre propios): alguien del equipo de seguridad o
   el propio director. Aparece en momentos de la historia, no se le puede matar y obliga a usar los escondites, que
   hoy casi no se usan.
5. **Hackeos con presión:** que el reto ocurra mientras algo se acerca (la puerta se golpea, el ruido atrae).
   Equivocarse hace ruido. Así lo educativo se vuelve parte del miedo, no una pausa.
6. **Prólogo jugable**, como en la v2: la casa con Sofía, el lobby con Leo y la oficina de día, caminando y hablando.
   Pocas tarjetas de hora. Que el jugador **vea** el piso 5 lleno de gente antes de verlo infectado.

## 5. Qué agregar

1. **Correr con Shift** (y el sigilo con otra tecla o al caminar despacio): el dilema correr y hacer ruido, o ir
   despacio y que te alcancen.
2. **Agarre y defensa:** cuchillo para soltarse (se desgasta), como objeto escaso.
3. **Puertas que se pueden atrancar** con un mueble para ganar tiempo.
4. **Sonido posicional:** gemidos y pasos que suenan más fuerte y más a un lado según dónde está el infectado. Es lo
   que más miedo da en un juego cenital.
5. **Leo antes del final:** dejarlo ver dos o tres veces durante la campaña (por cámaras, una sombra en el
   parqueadero, su voz por el radio). Así el jefe final pesa.
6. **Rango y tiempos al final:** tiempo de juego, muertes, hackeos sin ayuda y secretos encontrados, para rejugar.

## 6. Pantalla igual a la v2 y uso del ratón

### Pantalla
| | v1 hoy | v2 | Propuesta para la v1 |
|---|---|---|---|
| Ventana | 640 × 352 | 1152 × 648 (16:9) | **1152 × 648** |
| Vista de juego | 320 × 176 (2×) | 384 × 216 (3×) | **384 × 216 (3×)**: se ve un 20 % más del piso, con píxel nítido |
| Interfaz (GUI) | 640 × 352 | 576 × 324 (2×) | **576 × 324 (2×)** |
| Salas de pantalla completa (título, prólogo, final) | 640 × 352 | — | 576 × 324, dibujadas en la GUI |

- **Salas:** el cambio de vistas y puertos se hace en `tools/generar_mapas.py` (las 11 salas del mapa) y en las salas
  de título, prólogo y final.
- **Interfaz:** hay 145 coordenadas fijas pensadas para 640 × 352 en 26 archivos de interfaz. Se adaptan una a una
  (o con un factor común), revisando cada pantalla: HUD, inventario, mapa, diario, documentos, hackeo, título y
  pausa.
- **Atajos:** como en la v2, F4 para pantalla completa y Z para cambiar el acercamiento.

### Ratón
Se lleva el mismo esquema que ya funciona en la v2: cada opción tiene su caja, se resalta al pasar el ratón y se
elige con clic. Enter sigue sirviendo para pasar texto, pero no elige opciones. Dónde:
1. Menú de título, extras, opciones de audio y pausa.
2. Inventario: pestañas, ranuras, usar, combinar y ordenar. También el baúl, con los dos lados.
3. **Terminal de hackeo:** clic en la opción, ordenar con clics y botón «Enviar».
4. Documentos: flechas para pasar página y clic para cerrar.
5. Mapa y diario: pestañas con clic y la rueda para desplazarse.
6. Elecciones del prólogo y avisos de «Enter para continuar».
7. La mira dibujada (como en la v2), con el cursor del sistema oculto.

## 7. Iluminación y salas como en la v2

### Cómo está hoy
| | v1 (`main`) | Rama `ambiente-0.86` (sin probar) | v2 |
|---|---|---|---|
| Muros | Franjas oscuras planas, vistas desde arriba (`tlc_mapa_muro`); la sala parece un plano | Cara frontal de una baldosa en algunos muros | **Vista 3/4:** muro de 3 filas (1 de parte superior y 2 de cara), con sombra sobre el suelo |
| Suelo | Textura de mármol blanco muy clara, casi igual en todo el piso; parece nieve | Baldosa verde menta | Baldosa de 16 px con 8 variantes (gastada, agrietada, óxido) repartidas por peso |
| Oscuridad | Capa negra con huecos, en la GUI | La misma, con tinte verde azulado | Tinte multiplicado + oscuridad con huecos de luz + resplandor de color (`obj_luz`) |
| Luces | Fluorescentes dañados genéricos | Igual, más verdes | Luces con radio, color, parpadeo, hueco y brillo propios: rojo de emergencia, monitores, la luz cálida de la sala segura |
| Linterna | Rayos que se cortan con los muros (bien hecha) | Igual | Igual idea; la luz alcanza la cara del muro pero no lo atraviesa |

### Propuesta
- **No convertir los pisos actuales:** rediseñarlos una sola vez en el formato de la v2.
  - **Formato:** rectángulos en una rejilla de 16 px, muros de 2 baldosas de cara, puertas en huecos de 3 filas y
    validación de que todo el suelo sea alcanzable.
  - **Por qué una sola vez:** coincide con «pisos más pequeños y distintos» (sección 4); hacer las dos cosas por
    separado sería trabajo doble.
- **Traer de la v2:**
  - el generador de baldosas y caras (`generar_tiles.py`);
  - el de mapas (`generar_mapas.py`, con su comprobación de salas);
  - el sistema de luz (`obj_luz` y `scr_luz`): tinte, huecos, resplandor y la linterna con rayos.

  Se adapta a los datos de la v1: puertas de hackeo, llaves, notas, escondites, salas seguras y secretos.
- **Paleta por piso,** dentro del tono verde azulado de terror:
  - P5, gris frío;
  - P4, azul de servidores;
  - P3, ocre de archivo;
  - P2, blanco clínico manchado;
  - P1, mármol del vestíbulo;
  - sótano, hormigón.
- **El tejido R.P.D.** de la 0.86 se queda, pero solo donde la historia lo explica: P2 (el origen) y su avance hacia
  P3 por los conductos. No en todo el edificio.

## 8. Animaciones

### Personajes
| Personaje | Tiene hoy | Falta |
|---|---|---|
| **Alan** | Caminar e idle en 3 trajes; poses con 6 armas (30 fotogramas por arma) | Golpeado (retroceso), agarrado y forcejeando, muerte, agacharse y esconderse, manipular un panel (hackeo), recoger, abrir puerta, correr, linterna que tiembla |
| **Infectado** | Caminar 4 fotogramas por dirección, quieto 1 fotograma; al morir solo aparece un charco | Balanceo en reposo (nunca del todo quieto), arremetida, agarre y mordisco, tambaleo al recibir un tiro, caída y cuerpo en el suelo, levantarse (los «muertos» que se levantan), comer un cadáver |
| **Variantes** | Mismo sprite; tipo marcado con iconos | Cada tipo con su silueta: ciego, fotosensible, rastrero y corredor (sección 4) |
| **Leo jefe y director** | Caminar 4 fotogramas | Transformación (cinemática), ataque cargado, aturdido, muerte |
| **Sofía, Leo y compañeros (prólogo)** | Retratos y texto | Sprites caminando en el prólogo jugable |

**Cómo hacerlo:** los sprites de Alan ya se generan con `tools/generar_alan.py` y las armas con
`tools/generar_armas.py`. Se amplían con los estados que faltan y se crea un `generar_infectados.py` con los mismos
estados para cada variante. Cada animación se aprueba primero en una vista previa (como se hizo con las armas) y
luego en GameMaker.

### Entorno
- **Luces:**
  - fluorescentes con parpadeo e interrupción (ya existe);
  - chispas en cables rotos;
  - la luz roja de emergencia que gira o late.
- **Pantallas:** ruido de estática y logo de LabGit congelado. Solo en las que tienen energía.
- **Agua y humo:**
  - goteo de tuberías con charco que crece;
  - vapor de los conductos de P2;
  - humo en el sótano.
- **Sangre que gotea** desde un escritorio o un techo, solo donde cuenta algo.
- **Moscas** sobre los cadáveres.
- **Papeles** que se mueven con la corriente cerca de una ventana rota.
- **El tejido R.P.D.,** que late.
- **Cosas que se mueven por la historia:**
  - una puerta entreabierta que se cierra sola (susto real);
  - una silla de oficina que gira;
  - un teléfono que suena.

## 9. Decoración

**Lo que se ve hoy** (`docs/SALA_rm_p5.png`):
- muebles repartidos por «islas» sin lógica (sofás en mitad de un despacho);
- bloques grises vacíos en lugar de escritorios en el open plan;
- objetos de los paquetes con perspectivas distintas;
- círculos azules visibles (marcadores);
- papeles y sangre al azar en cada sala;
- suelo blanco muy claro.

**Reglas propuestas:**
1. **Cada sala, una plantilla según su uso** (oficina, open plan, cocina, baños, servidores, archivo, enfermería,
   laboratorio, sala segura). La plantilla dice qué va contra la pared, qué va en el centro y cómo se orienta:
   sillas hacia los monitores, mesas en filas, archivadores contra el muro.
2. **Una escena por sala que cuente algo:**
   - una barricada de escritorios contra una puerta;
   - sillas volcadas en la dirección de la huida;
   - un puesto con el café a medias y el bolso;
   - una camilla con correas rotas en P2.
3. **Decoración en la cara de los muros** (que la 3/4 permite): ventanas, pizarras con código, carteles de LabGit,
   relojes parados en las 15:00, extintores y avisos de evacuación.
4. **Menos objetos sueltos y más detalle donde se mira:** esquinas, puertas y escondites.
5. **Una sola perspectiva y paleta:** cada objeto de los paquetes pasa por el mismo adaptador de estilo; se quitan
   los que no encajan.
6. **Sin marcadores visibles:** los objetos recogibles brillan levemente al iluminarlos con la linterna.

## 10. Orden recomendado (actualizado)

Se trabaja **sobre la v1, por pasos y sin rehacer desde cero** (lo pide el `CLAUDE.md` de la v1). Las piezas que ya
funcionan en la v2 (luz, baldosas, muros 3/4, generador de mapas, terminal y ratón) **se traen y se adaptan**, no se
reescriben. El juego queda jugable al final de cada fase.

1. **Base (2-3 sesiones):**
   - rama `v1.1` desde `main`;
   - pantalla de 1152 × 648;
   - ratón en toda la interfaz.

   **Estado (22 de noviembre):** hecho en el commit `463462d`, sin probar en GameMaker.

   Las **21 salas antiguas** (no 24) se quitan en la fase 3:
   - su código vive en 11 scripts y unas 15 pruebas;
   - ese código (dibujo de salas, rutas del diario, refugios viejos) lo sustituye el motor visual de la v2;
   - hacerlo ahora sería reescribirlo dos veces.
2. **Amenaza (1 sesión):** velocidades, correr, agarre, menos armas, munición por piso y sustos con consecuencia.
   Se prueba en los pisos actuales: es lo que más miedo añade con menos trabajo.
3. **Motor visual de la v2 (2-3 sesiones):** luz, baldosas, muros 3/4 y generador de mapas, primero en un piso de prueba. Con él se quitan las 21 salas antiguas y su código.
4. **Pisos nuevos (1-2 sesiones por piso):** P5 primero; cada piso más pequeño, con su regla, su paleta, su
   decoración por plantillas y su sangre con sentido.
5. **Animaciones (3-4 sesiones):** primero los infectados (arremetida, agarre, tambaleo, caída) y Alan (golpeado,
   agarrado, muerte, hackear). Después las variantes, los jefes y el entorno.
6. **Perseguidor y prólogo jugable (3-4 sesiones).**

Cada fase se prueba en GameMaker antes de seguir. No se tocan los 36 sprites provisionales ni el rig modular inactivo
hasta que esté claro qué los sustituye.

## 11. Orden anterior (referencia)

1. **Base técnica (1-2 sesiones):** quitar las 24 salas antiguas y su código; luego pantalla 1152 × 648 y ratón en
   toda la interfaz. Es lo que pediste explícitamente y lo que más se nota al abrir el juego.
2. **Amenaza (1 sesión):** velocidades, correr, agarre, menos armas, munición calculada por piso y sustos con
   consecuencia. **Es el cambio que más miedo añade con menos trabajo.**
3. **Ambiente (2-3 sesiones):** sangre que cuenta historia, luz coherente con el apagón, menos notas y mejores, y
   una regla propia por piso.
4. **Enemigos y perseguidor (2-3 sesiones):** tipos reconocibles por su aspecto y el perseguidor.
5. **Prólogo jugable (2 sesiones),** reutilizando el motor de guion de la v2.

Cada fase se prueba en GameMaker antes de pasar a la siguiente. Como la v1 está congelada en la etiqueta `v1.0`,
conviene trabajar en una rama nueva (por ejemplo, `v1.1`), sin tocar la etiqueta.

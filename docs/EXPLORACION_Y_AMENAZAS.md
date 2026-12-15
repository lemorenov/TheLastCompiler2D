# Exploración y amenazas

Este documento explica cómo se mueve Alan por el edificio, cómo interactúa con lo que encuentra y cómo se comportan los infectados que lo persiguen. Cubre las historias HU-05 (SCRUM-13), HU-07 (SCRUM-15) y HU-17 (SCRUM-22).

## 1. Movimiento de Alan y colisiones (HU-05)

El movimiento está en `work/objects/obj_alan/Step_0.gml` y las velocidades en `tlc_alan_velocidad` (`work/scripts/scr_tlc_mundo/scr_tlc_mundo.gml`).

**Controles**

| Tecla | Acción | Velocidad (px por fotograma) | Ruido de pasos |
|---|---|---|---|
| `W` `A` `S` `D` | Caminar | 1,7 | Normal (radio de 96 px) |
| `Shift` + dirección | Sigilo | 0,9 | Ninguno |
| `Espacio` + dirección | Correr | 2,6 | Fuerte (radio de 176 px) |

* Si se pulsan `Shift` y `Espacio` a la vez, gana el sigilo.
* En diagonal el vector se normaliza, así que Alan no va más rápido al pulsar dos teclas.
* Alan mira hacia donde realmente se mueve: si choca con algo y se desliza por el borde, el sprite gira hacia el deslizamiento y no hacia la tecla pulsada.
* La animación cambia de ritmo: más lenta en sigilo (0,5) y más rápida al correr (1,4). Quieto, queda en la pose de reposo mirando a la última dirección.

**Muros, puertas y muebles**

* El movimiento se comprueba por separado en el eje horizontal y en el vertical. Si el siguiente paso choca con un `obj_pared`, ese eje no avanza, pero el otro sí; por eso Alan se desliza a lo largo de las paredes en lugar de quedarse pegado.
* Una puerta (`obj_puerta_alan`) solo deja pasar si está abierta. Cerrada se comporta como un muro.
* Los muebles del mapa (`work/scripts/scr_tlc_mapa_datos`) tienen una marca que dice si son sólidos. Los sólidos (escritorios, estantes, servidores, sofás, máquinas, barricadas...) se convierten al cargar la sala en obstáculos invisibles (`obj_tlc_obstaculo`, hijo de `obj_pared`) y bloquean igual que un muro. Los pequeños, como sillas, papeleras o lámparas, no son sólidos y se pueden atravesar.
* Además, la posición se limita a los bordes de la habitación, así que Alan nunca sale del mapa.
* Mientras hay una interfaz abierta (un hackeo, el inventario, una nota) o un infectado lo tiene agarrado, Alan no se mueve.

## 2. Interacción con E y su rango (HU-07)

La interacción está en `work/scripts/scr_tlc_interaccion/scr_tlc_interaccion.gml` (funciones `tlc_candidato` y `tlc_take`). En cada fotograma, el gestor de partida (`obj_gestor_partida`, Begin Step) recorre los objetos con los que se puede interactuar, mide la distancia a Alan y elige **el más cercano** que esté dentro de su rango. Ese es el único que responde a `E`.

**Qué objetos se usan con E**

* **Puertas** (`obj_puerta_alan`): abren y cierran. Si están bloqueadas, piden una llave o, si son electrónicas, abren el hackeo (ver `docs/DESAFIOS.md`). Una puerta abierta no se cierra si Alan está parado en el marco.
* **Cajones** (`obj_cajon_llave`) y el **computador de Alan** (`obj_pc_alan`).
* **Elementos del mapa** (`obj_tlc_elemento`): objetos para recoger, notas y documentos, escondites, puntos de guardado en las salas seguras, escaleras y ascensores para cambiar de sala, baúles, cuadros, el carro del sótano, etc.

**A qué distancia**

| Objeto | Rango | Detalle |
|---|---|---|
| Puertas y cajones | 24 px | Se mide al borde más cercano del objeto, no a su centro. Al cajón hay que acercarse por delante (por abajo). |
| Computador de Alan | 20 px | Hay que estar delante del escritorio, no detrás. |
| Elementos del mapa | 26 px | Se mide al centro del objeto. |
| Secretos (paredes falsas, objetos ocultos) | 18 px | Además tienen que estar visibles. |

En todos los casos se exige **línea libre**: si hay un muro entre Alan y el objeto, no cuenta aunque esté cerca.

**Qué ve el jugador**

* Cuando un elemento está en rango, abajo en el centro de la pantalla aparece el aviso `[E]` con lo que va a hacer (por ejemplo, `[E]  Recoger las llaves de tu carro`).
* Si Alan está **lejos**, no aparece el aviso y pulsar `E` no hace nada: ningún objeto queda seleccionado. Hay que acercarse.
* `E` tampoco responde si hay un menú, la pausa o un panel abierto, durante un cambio de sala o si Alan está escondido (ahí `E` sirve para salir del escondite).
* Cada pulsación se usa una sola vez (`global.entrada_usada`), así que una `E` no abre una cosa y la cierra en el mismo fotograma.
* Al abrir una interfaz, Alan deja de moverse desde ese mismo fotograma.

## 3. Comportamiento de los infectados y cómo evadirlos (HU-17)

La lógica está en `work/objects/obj_infectado/Step_0.gml`, y la percepción y las velocidades en `work/scripts/scr_tlc_mundo/scr_tlc_mundo.gml` (`tlc_enemy_detecta`, `tlc_enemy_oye`, `tlc_enemy_velocidad`). El agarre está en `work/scripts/scr_tlc_supervivencia/scr_tlc_supervivencia.gml`.

**Estados de un infectado**

1. **Patrulla.** Va y vuelve entre su punto de inicio y su punto de patrulla, despacio (45 % de su velocidad de persecución). Si está muy lejos de Alan (más de 560 px) se queda quieto para no gastar cálculo.
2. **Perseguir.** Cuando ve a Alan, va hacia él a toda velocidad y recuerda dónde lo vio. Mientras lo sigue viendo, la memoria se renueva.
3. **Buscar.** Si pierde de vista a Alan, sigue unos 2,5 segundos (150 fotogramas) y luego va, más lento (75 %), al último lugar donde lo vio.
4. **Abandonar.** Si al llegar ahí no lo encuentra, se rinde y vuelve a su patrulla.
5. **Investigar.** Si oye un ruido, va al punto del ruido, se queda un rato y, si no encuentra nada, vuelve a patrullar.

Para moverse usan una rejilla de caminos (`mp_grid`) que rodea muros, muebles sólidos y puertas cerradas, y la recalculan cada 24 fotogramas. **No abren puertas**: una puerta cerrada los frena. Si no encuentran ruta, caminan en línea recta deslizándose por las paredes.

**Velocidad según la dificultad** (persecución, px por fotograma)

| Fácil | Normal | Difícil | Profesional |
|---|---|---|---|
| 1,15 | 1,45 | 1,6 | 1,8 |

Alan camina a 1,7: en Normal se escapa caminando por poco; corriendo (2,6) se escapa seguro, pero hace ruido.

**Cómo detectan a Alan**

* Siempre necesitan **línea de visión**: un muro o una puerta cerrada en medio los ciega.
* A menos de 28 px lo detectan siempre, sea del tipo que sea.
* **Normales (piel gris):** ven hasta 156 px dentro de un cono de 75° a cada lado de hacia donde miran. Por la espalda no ven.
* **De luz (pálidos y azulados):** solo ven a 56 px, pero si Alan les apunta con la linterna encendida (hasta 144 px y unos 28° de haz) lo detectan.
* **De oído (amarillentos):** casi ciegos, pero oyen ruidos a 1,5 veces la distancia normal.
* Bajo una **luz de sensor** encendida (Piso 1), Alan se ve desde más lejos (hasta un 60 % más) y con más ángulo.

**Ruido**

* Caminar hace ruido de pasos (radio de 96 px); correr casi lo dobla (176 px).
* El **sigilo** (`Shift`) no hace ningún ruido de pasos, pero no vuelve a Alan invisible: si lo ven, lo persiguen igual.
* Los disparos, las alarmas y los fallos en un hackeo también hacen ruido y atraen a los infectados.
* Cerca de las salas de servidores (Piso 2), el zumbido tapa los pasos de Alan y los infectados de dentro oyen peor.

**El ataque**

* A menos de 44 px, si lo está viendo, el infectado tiembla y se **lanza** (arremetida) hacia Alan.
* A menos de 19 px prepara un golpe y lo **agarra**. Para soltarse hay que pulsar `E`, `Espacio` o clic sin parar: 4, 6, 8 o 9 pulsaciones según la dificultad, en un tiempo cada vez más corto. Si se suelta, recibe un arañazo (6 de daño); si no, un mordisco (28). Después el infectado queda aturdido un momento.
* Si otro infectado ya lo tiene agarrado, el segundo solo da un zarpazo (14).

**Cómo evadirlos**

* **Escondites** (cubículos de baño, entre estanterías, bajo las mesas del open space, junto a la jaula de racks...): se entra con `E` y se sale con `E` o clic derecho. Solo se puede entrar si **nadie lo está viendo** (si no, sale el aviso "Te están viendo. Rompe la línea de visión primero."). Al esconderse se apaga la linterna y, mientras está oculto, ningún infectado lo detecta ni lo puede agarrar; terminan perdiéndolo y vuelven a patrullar.
* **Salas seguras:** los infectados no pueden entrar, no detectan a Alan dentro y no hacen caso a los ruidos que salen de ellas. Ahí se guarda la partida.
* **Puertas:** cerrar una puerta detrás de Alan corta la línea de visión y su camino.
* **Luz:** con los infectados de luz conviene no apuntarles con la linterna (o apagarla con `F`).
* **Romper la línea de visión** doblando una esquina y moverse en sigilo hace que pasen de perseguir a buscar y luego abandonen.

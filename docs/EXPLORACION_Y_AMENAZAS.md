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

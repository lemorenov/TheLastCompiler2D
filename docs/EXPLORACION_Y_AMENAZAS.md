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

# Rediseño definitivo del mapa — «La Torre» (v2.1)

> **Estado: propuesta para aprobar.** Aún no hay nada implementado. Fecha: 2 de noviembre de 2026. Base: 0.57.1.
>
> **Cambios respecto a v2.0, según tu revisión:**
> - Pisos más grandes, organizados en tres alas.
> - Pasillos en anillo y transversales.
> - Más de 110 espacios con distintas funciones.
> - 12 salas secretas.
> - Se mantienen el atrio y sus 3 módulos.

---

## 1. Por qué el mapa actual se siente básico

Todas las salas de exploración actuales son **la misma caja de 640×352** (40×22 baldosas de 16 px). Cada una tiene un borde de muros, dos o tres tabiques y entre 3 y 4 muebles dibujados como rectángulos. Las salidas son flechas en las esquinas y no hay pasillos. El refugio es la mitad izquierda de una sala grande, marcada solo por código.

**Cambio de unidad de diseño:** hasta ahora, «una room = una sala». En adelante, **«una room = un ala de un piso»**, con pasillos, puertas numeradas y muchas oficinas reales dentro.

---

## 2. Referencias (principios, no copia)

| Principio de la comisaría de RE2 (2019) | En «La Torre» |
|---|---|
| Vestíbulo monumental como eje, con una estatua que pide piezas | **Atrio de triple altura (P1–P3)** con el monumento **«El Primer Compilador»** y **3 módulos de núcleo** (Red, Datos, Lógica). Cada módulo se gana con un reto educativo. |
| Ver el objetivo antes de alcanzarlo | En P4 se ve en las cámaras del NOC. En P3, desde el balcón del atrio. |
| Puertas con símbolo vistas mucho antes que su llave | **Llaves con símbolos de programación**: `{ }`, `;` y `#`. |
| Atajos que se abren desde el otro lado | Escalera de evacuación, escalera mecánica del atrio, persiana y conducto de ventilación. |
| Salas seguras pequeñas y aparte | 4 rooms propias de 320×176. |
| Pasillos largos con muchas puertas y cada sala distinta | **Pasillos en anillo con oficinas numeradas** (501, 502…), cada una con función, mobiliario y detalle propios. |
| Secretos en el escenario (pasajes, cajas fuertes, mecanismos) | **12 salas secretas** que se revelan con linterna, herramientas o retos de lógica. |

Fuentes: [GameRevolution, llaves de RE2](https://www.gamerevolution.com/?p=482437) · [PC Gamer, making-of de la comisaría](https://www.pcgamer.com/uk/the-making-of-resident-evil-2-remakes-raccoon-city-police-department) · [Dread Central, entornos de Resident Evil](https://www.dreadcentral.com/editorials/481793/hell-house-how-resident-evil-unsettles-with-environments-2/) · [BCMCR, salas seguras](https://bcmcr.org/research/the-use-and-misuse-of-safe-spaces-in-survival-horror-video-games) · [Designing Buildings, core and shell](https://designingbuildings.co.uk/wiki/Core_and_shell) · [Georgia Tech, planta y circulación](https://repository.gatech.edu/entities/publication/1dc9c5b2-a361-462d-9a84-33ddd5182fa3).

---

## 3. Escala y estructura común de cada piso

### Escala

- **1 baldosa = 16 px ≈ 0,8 m.** Alan mide unas 2 baldosas de alto.
- **Cada piso tiene 3 alas**, y cada ala es una room de GameMaker de **1440×1056 px** (90×66 baldosas, ≈ 72 × 53 m). El piso completo mide **4320×1056 px**, unos 3,5 × 3 veces la superficie de las 20 salas actuales juntas por piso.
- Cruzar un piso de punta a punta lleva unos **30 segundos andando**. Es parecido a los pasillos largos de la comisaría.
- Las alas se conectan por **puertas cortafuego en los pasillos**. Al cruzarlas cambia la room, como en RE.

### Plantilla de planta (igual en todos los pisos, para orientarse)

```
              ALA OESTE                     CENTRO                        ALA ESTE
     +----+----+----+----+----+  +----+----+----+----+----+  +----+----+----+----+----+
  N  | x01| x02| x03| x04| x05|  | x10| x11| x12| x13| x14|  | x18| x19| x20| x21| x22|  ← oficinas exteriores (ventanas)
     +-D--+-D--+-D--+-D--+-D--+  +-D--+-D--+-D--+-D--+-D--+  +-D--+-D--+-D--+-D--+-D--+
     |=========== PASILLO NORTE ====║=========== PASILLO NORTE ===║========== PASILLO NORTE =========|
     +-D--+ ║ +-D---+-D---+         +------ NÚCLEO CENTRAL ------+         +-D---+-D---+ ║ +-D--+
     | x06| ║ | x07 | x08 |   CF    | ESC.EVAC | ASC ASC ASC | WC|   CF    | x15 | x16 | ║ | x23|
     +----+ ║ +-----+-----+   ║     +-----------------------------+   ║     +-----+-----+ ║ +----+
     | x09| ║  PASILLO        ║        ATRIO (P1–P3)  /  open plan       ║        PASILLO   ║ | x24|
     +----+ ║  TRANSVERSAL O  ║        o sala grande (P4–P5)             ║    TRANSVERSAL E ║ +----+
     |=========== PASILLO SUR ======║=========== PASILLO SUR =====║========== PASILLO SUR ===========|
     +-D--+-D--+-D--+-D--+-D--+  +-D--+-D--+-D--+-D--+-D--+  +-D--+-D--+-D--+-D--+-D--+
  S  | ...oficinas exteriores...|  | ...oficinas exteriores...|  | ...    | ESC. SERVICIO (SE)     |
     +----+----+----+----+----+  +----+----+----+----+----+  +----+----+----+----+----+

  CF = puerta cortafuego (cambio de room)   ║ = pasillo   D = puerta numerada
```

- **Pasillo en anillo** (norte, sur y los dos transversales) alrededor del núcleo. Las oficinas exteriores dan a las ventanas y las interiores al núcleo.
- **Numeración real en las puertas**: piso + número (507, 312…). El jugador puede orientarse leyendo las placas, y el mapa usa los mismos números.
- **Cada ala tiene su sentido de recorrido:** el pasillo transversal une norte y sur, así que **siempre hay dos caminos** para ir a un punto. Sirve para esquivar enemigos y crea bucles.
- Las oficinas grandes (open plan, data center, archivo) ocupan varias «casillas» de la plantilla.

---

## 4. Catálogo de oficinas por piso

**Cómo leer las tablas:**
- **Pasillo:** N (norte), S (sur), TO (transversal oeste), TE (transversal este), C (centro).
- **Clave** de la columna «Juego»: ★ sala segura · 🔒 puerta con símbolo · E puerta electrónica (hackeo) · H escondite · ✦ objeto clave · ◆ sala secreta.
- **Cada tipo de oficina tiene su propio juego de mobiliario** (§6), así que dos oficinas nunca se ven iguales.

### P5 — Desarrollo de software (piso de Alan) · 24 espacios
> **Propuesta inicial, superada.** Lo implementado está en `tools/mapas/p5.py` (versión 0.58: 19 espacios; ver §11).
**Identidad:** fluorescentes que parpadean, monitores encendidos con código y papeles por el suelo. **Amenaza:** compañeros infectados entre los cubículos.

| Nº | Espacio | Pasillo | Juego / detalle |
|---|---|---|---|
| 501 | **Oficina de Alan** | N-oeste | Inicio. Hackeo de la puerta (tutorial). Cajón con la llave del archivo. |
| 502 | Despacho de Leo | N-oeste | Su taza, el ranking de cafés y una foto con Alan. **Lore.** |
| 503 | Sala de reuniones «Turing» | N-oeste | Pequeña. Pizarra con un diagrama de flujo (pista para un reto). |
| 504 | Cabinas telefónicas | N-oeste | Dos cabinas acústicas. **H** |
| 505 | Sala de impresoras y copias | TO | Fotocopiadora atascada. ◆ **pared falsa** |
| 506 | Cuarto de limpieza | TO | Carro, cubos y una lejía derramada. **H** |
| 507 | Open plan Backend | C | Filas de cubículos, columnas y monitores. Primer grupo de infectados. |
| 508 | Open plan Frontend | C | Cubículos con maquetas de diseño en las paredes. |
| 509 | Sala de QA | C | Estanterías con móviles y tabletas de prueba que vibran solas. |
| 510 | Cocina office P5 | N-centro | Nevera abierta, microondas encendido y un botiquín. |
| 511 | Sala de reuniones «Lovelace» | N-centro | 🔒 `;` Expediente y Momo. |
| 512 | Sala de descanso gamer | N-centro | Futbolín y una recreativa de **Battle City** (conecta con el expediente 1). Momo. |
| 513 | Sala de capacitación | S-centro | Aula con pizarras de pseudocódigo (pistas para los retos). |
| 514 | Estudio de diseño UX | S-centro | Maniquíes llenos de *post-its*. Escena inquietante. |
| 515 | Sala de videoconferencia | S-centro | Pantalla congelada en la llamada de Leo de las 15:00. **Lore.** |
| 516 | Despacho del jefe de desarrollo | S-oeste | Nota con la contraseña de un servidor de P4. |
| 517 | Baños oeste | S-oeste | Espejos rotos. **H** en un cubículo. |
| 518 | **Cuarto de seguridad P5** | TE | **★ S1.** Linterna, cuchillo y plano de P5. |
| 519 | Cuarto de comunicaciones (IDF) | TE | E Rack pequeño y una batería. |
| 520 | Antesala ejecutiva / secretaría | N-este | Agenda del director con la hora «16:00 — protocolo». |
| 521 | **Dirección general** | N-este | 🔒 `{ }` Jefe opcional. AK. |
| 522 | Baño ejecutivo | N-este | ◆ **espejo** que lleva a la sala de pánico. |
| 523 | Archivo de proyectos | S-este | Archivadores con planos de la torre (revela el mapa de P5 entero). |
| 524 | Escalera de servicio | SE | Bajada a P4. |

### P4 — Infraestructura y TI · IMPLEMENTADO en 0.59 (14 espacios, sala segura S2 y un secreto)
> Fuente de verdad: `tools/mapas/p4.py`. Sustituye a la propuesta inicial de 22 espacios.

**Identidad:** frío azulado, LEDs de los racks y ruido de ventiladores. **Amenaza:** técnicos sensibles a la luz.

**Organización (distinta de P5):** al oeste **no hay pasillo**. Son dos naves que se cruzan por dentro:
- el **centro de datos**, con filas de racks;
- la **sala del lucernario**, con una **pasarela sobre el vidrio del atrio**.

Al este hay un pasillo técnico corto. El pasillo de servicio va de punta a punta por el sur.

```
+------------------------------------------------+ +-------------------+-----------------+
| 411 CENTRO DE DATOS  (racks en filas)     CRAC | | 401 NOC [E]       | 402 HELP DESK   |
|  ====  ====  ====  ====  ====  ====            ===  modulo RED        |                 |
+--------------------------D---------------------+ +===== PASILLO TECNICO NORTE ========+
| 410 SALA DEL LUCERNARIO                        | |EVAC|ASC|ASC|  407 ELECTRICO [E]   415 SYSADMIN |
|   [ vidrio sobre el atrio ]                    | |    |   |   |  (tarjeta)                        |
|   ======== pasarela ========                   | |    |   |   |  ★ S2 418     | 419 | ◆ RPD      |
|   [ vidrio sobre el atrio ]                    | |    |   |   |               |     |            |
+--D---------------------------------------------+ +----+---+---+---------------+--D--+------------+
|=========================== PASILLO DE SERVICIO ======================================|
| 406 TALLER | 404 # | 409 ; | 416 CINTOTECA | 421 BANOS | 524 ESCALERA | 420 MONTACARGAS |
```

| Nº | Espacio | Juego |
|---|---|---|
| 411 | Centro de datos | Racks, escondite entre filas, Momo. |
| 410 | Sala del lucernario | Pasarela sobre el atrio; abajo se ve el monumento. Momo en la pasarela. |
| 401 | NOC | `[E]` hackeo. **Módulo RED.** Cámaras del atrio (foreshadowing). |
| 402 | Help desk | Tickets sin atender (lore). Munición. |
| 407 | Cuarto eléctrico | `[E]` hackeo. **Tarjeta de mantenimiento** (lector de P3). |
| 415 | Administrador de sistemas | PC con la clave «compilar»: pista del secreto. |
| 419 | Servidores antiguos | El «rack 7» esconde el secreto. |
| ◆ | Laboratorio R.P.D. | Expediente «HELLO WORLD» y Momo. |
| 406 | Taller | **Llave #.** |
| 404 | Almacén de hardware | `[#]` **Llave de hemeroteca** (para P3) y suministros. |
| 409 | Vestuarios técnicos | `[;]` Cartuchos. |
| 416 | Cintoteca | Disco de respaldo y registro de copias. |
| 421 | Baños inundados | Charco, escondite. |
| 420 | Montacargas | Sin energía (atajo al sótano en M4). |
| 418 | **★ S2 Oficina del turno de TI** | Room aparte: guardar y baúl. |

### P3 — Administración y archivo · IMPLEMENTADO en 0.59 (15 espacios y un secreto; sin sala segura)
> Fuente de verdad: `tools/mapas/p3.py`. Sustituye a la propuesta inicial de 22 espacios.

**Identidad:** madera, moqueta y silencio de biblioteca. **Amenaza:** archiveros de oído fino.

**Organización (distinta de P5 y P4):** al oeste hay un **balcón que rodea el vacío del atrio**, abierto a los dos pasillos. Desde él se ve el monumento, en P1. Despachos de madera en el resto del piso.

```
| 301 RRHH | 304 LEGAL | 306 HEMEROTECA [llave P4] | 312 JUNTAS [{ }] | 318 MARKETING | 319 BIBLIOTECA |
|================================ PASILLO NORTE =======(A1 evacuacion)=============================|
| BALCON DEL ATRIO                                 |EVAC|ASC|ASC| 307 DEPOSITO [E: SQL] | ◆ BOVEDA |
|    +----------- vacio del atrio -----------+     |    |   |   |  estanterias          |----------|
|    |        (monumento abajo, en P1)       |     |    |   |   |  modulo DATOS         | 314 #    |
|    +---------------------------------------+     |    |   |   |                       |          |
|================================ PASILLO SUR ====================================================|
| 309 CORREO | 315 AUDITORIA | 303 ENTREVISTAS | 316 TESORERIA | 320 BANOS | 524 ESCALERA | 321 MICROFILM |
```

| Nº | Espacio | Juego |
|---|---|---|
| — | Balcón del atrio | Vista del monumento, nota. |
| 301 | Recursos humanos | Fichas de Alan y Leo (lore). |
| 304 | Departamento legal | Munición. |
| 306 | Hemeroteca | `[llave de hemeroteca de P4]` **Fusible** (baja a P2). Momo. |
| 312 | Sala de juntas | `[{ }]` (la llave está en P2). |
| 318 | Comunicación y marketing | Maniquíes, Momo. |
| 319 | Biblioteca técnica | Escondite, batería. |
| 307 | Depósito de estanterías | `[E]` **reto SQL fijo**. **Módulo DATOS.** |
| ◆ | Bóveda del archivo | Pista en el microfilm 321. Expediente «EL ÚLTIMO COMPILADOR» y Magnum. |
| 314 | Contabilidad | `[#]` **Escopeta** y cartuchos. |
| 309, 315, 303, 316, 320, 321 | Correo, auditoría, entrevistas, tesorería, baños, microfilm | Notas de lore, disco, escondites. |
| A1 | Puerta de evacuación | Se desatranca aquí. **Atajo P3 ⇄ P5.** |

### P2 — I+D y servicio médico · 22 espacios
> **Propuesta inicial, superada.** Lo implementado está en `tools/mapas/p2.py` (versión 0.60: 15 espacios; ver §11 (M3)).
**Identidad:** blanco clínico, luz de emergencia roja intermitente y alarmas. Aquí empezó el brote. **Amenaza:** pacientes de cuarentena, más resistentes.

| Nº | Espacio | Pasillo | Juego / detalle |
|---|---|---|---|
| 201 | **Laboratorio de pruebas principal** | N-oeste | E (reto «orden» fijo actual). ✦ **Módulo LÓGICA** y ✦ **llave `{ }`**. |
| 202 | Laboratorio de usabilidad | N-oeste | Espejo unidireccional. ◆ **sala de observación** |
| 203 | Laboratorio de prototipos de hardware | N-centro | Brazos robóticos y placas. |
| 204 | Sala limpia | N-centro | Esclusa y trajes colgados (parecen personas). |
| 205 | Sala de pruebas | TO | 🔒 `#` Expediente «Proyecto R.P.D.» y uniforme. |
| 206 | Biobanco | TO | Congeladores con alarma de temperatura. |
| 207 | Sala de esterilización | TO | Autoclaves. Ruido cíclico. |
| 208 | Balcones del atrio | C | Escalera mecánica detenida (**A2**, se abre desde P1). |
| 209 | Sala de espera médica | C | Sillas en fila y un dispensador de turnos. |
| 210 | **Enfermería** | S-centro | Camillas. ✦ Llave de cuarentena (cadena actual). **H** |
| 211 | **Consultorio médico** | S-centro | **★ S3** |
| 212 | Farmacia | S-centro | Reja con candado: reto de lógica para abrirla. Botiquines. |
| 213 | Radiología | S-oeste | Sala oscura con negatoscopio encendido. |
| 214 | Cuarentena — antesala | N-este | Esclusa doble. |
| 215 | **Cuarentena — celdas** | N-este | ✦ **Pase de acceso a P1.** |
| 216 | Descontaminación | TE | Duchas químicas. |
| 217 | Gimnasio corporativo | TE | Máquinas y espejos. Momo. **H** |
| 218 | Vestuarios del gimnasio | S-este | Taquillas personales. |
| 219 | Sala de servidores de I+D | S-este | E (reto del banco). Munición MP5. |
| 220 | Baños | S-oeste | — |
| 221 | Laboratorio sellado | — | ◆ **paciente cero** (acceso por la ventilación) |
| 222 | Escalera de servicio | SE | Sube a P3. |

### P1 — Vestíbulo · 20 espacios
> **Propuesta inicial, superada.** Lo implementado está en `tools/mapas/p1.py` (versión 0.60: 13 espacios; ver §11 (M3)).
**Identidad:** el lobby del prólogo de las 07:40, ahora a oscuras. Entra luz anaranjada del atardecer por la fachada de vidrio. **Amenaza:** el grupo más numeroso del juego, que viene del comedor.

| Nº | Espacio | Pasillo | Juego / detalle |
|---|---|---|---|
| — | **Atrio y monumento «El Primer Compilador»** | C | **3 ranuras.** Con los 3 módulos se abre el acceso al sótano. |
| — | Recepción principal | C | El mostrador donde Leo bromeaba. ✦ **Llave `;`** y nota de Leo. |
| — | Control de acceso | C | Torniquetes bloqueados (rodeo obligatorio por los pasillos). |
| 101 | Comedor principal | TO | **Horda dormida: hacer ruido es morir.** |
| 102 | Cocina industrial | TO | Cámara frigorífica. **H** |
| 103 | Despensa | TO | Suministros. |
| 104 | Barra de café | N-oeste | Donde Alan y Leo apostaban cafés. **Lore.** |
| 105 | Auditorio | N-centro | 🔒 `;` Escenario y butacas. Momo. |
| 106 | Cabina de proyección | N-centro | ◆ **trampilla bajo el escenario** |
| 107 | Sala de exposiciones | N-este | Vitrinas con la historia de la empresa y del Primer Compilador. **Pista sobre los módulos.** |
| 108 | Guardería corporativa | N-este | Vacía. Dibujos en las paredes y música de cuna en bucle. **Atmósfera.** |
| 109 | **Vigilancia / CCTV** | TE | Cámaras de todo el edificio: **indica qué módulo te falta**. |
| 110 | Oficina de seguridad física | TE | Taquillas de guardias con munición. |
| 111 | Correo y paquetería | S-este | Carros de paquetes. **H** |
| 112 | Primeros auxilios del lobby | S-este | Un vendaje. |
| 113 | Sala de reuniones para visitas | S-oeste | — |
| 114 | Kiosco / tienda | S-centro | Rejas a medio bajar. |
| 115 | Baños públicos | S-oeste | — |
| 116 | Escalera mecánica | C | **A2** hacia P2. |
| 117 | Escalera de servicio | SE | Sube a P2. |

### Sótano — Parqueadero · 8 espacios
| Espacio | Juego / detalle |
|---|---|
| Sala técnica bajo el monumento | Llegada desde el atrio. Generadores. |
| Cuarto de bombas | Agua en el suelo (ruido al pisar). |
| **Garita del parqueadero** | **★ S4** |
| Parqueadero zona A | Pilares y autos. Infectados. |
| Parqueadero zona B | **Encuentro con Leo** y **plaza 17**. |
| Rampa vehicular | Cerrada (barrera de la cuarentena). |
| Trastero | ◆ **garaje privado del director** |
| Montacargas | Atajo final hacia P4. |

**Total: unos 118 espacios** (24 + 22 + 22 + 22 + 20 + 8), frente a los 20 actuales.

---

## 5. Salas secretas (12)

Cada sala secreta usa **una forma distinta de revelarse**, casi siempre apoyada en mecánicas que ya existen:
- La **linterna** que descubre lo oculto ya está en el código (`tlc_f2_hidden_visible`).
- Los **retos educativos.**
- Las **notas.**

| # | Sala secreta | Dónde | Cómo se descubre | Recompensa |
|---|---|---|---|---|
| ◆1 | **Cuarto del primer servidor** | Tras la pared falsa de la 505 | Con la linterna se ven marcas de arrastre en el suelo y E sobre la pared. | Expediente «HELLO WORLD» y Momo. |
| ◆2 | **Sala de pánico del director** | Tras el espejo de la 522 | Una nota de la secretaría (520) habla del «espejo que no refleja». | Munición AK, diario del director y mejora de linterna (más alcance). |
| ◆3 | **Laboratorio «R.P.D.»** | Tras un rack de la 419 | Reto «orden»: la secuencia de apagado correcta desliza el rack. | Expediente «PROYECTO R.P.D.» (desbloquea el traje). |
| ◆4 | **Conducto de ventilación** | 413 ⇄ 406 | ✦ Destornillador en la rejilla. Gateas a media velocidad. | **Atajo secreto** de P4 y Momo dentro del conducto. |
| ◆5 | **Bóveda del archivo** | Dentro de la 307 | **Reto de ordenamiento:** colocar las estanterías por año (algoritmo de ordenación). | Expediente «EL ÚLTIMO COMPILADOR» y **mejora de mochila (+2 casillas)**. |
| ◆6 | **Caja fuerte tras el cuadro** | 312 | La linterna revela que el marco no cuelga recto. Código en **binario** (pista en la 302). | Cargador ampliado para la pistola. |
| ◆7 | **Sala de observación** | Tras el espejo de la 202 | Desde el lado del laboratorio no se ve nada. Se entra por el falso techo de la 203. | Grabaciones del experimento (lore central). |
| ◆8 | **Paciente cero** | Laboratorio sellado 221 | Solo por la ventilación desde la 207, con el destornillador. | Expediente «SIETE MINUTOS» y la verdad del brote. |
| ◆9 | **Pasaje bajo el escenario** | 106 ⇄ 101 | Trampilla en la cabina de proyección (con la linterna). | **Ruta para rodear la horda del comedor.** |
| ◆10 | **Despensa tapiada** | Cocina 102 | Pared de azulejos distinta (linterna). Se rompe con el cuchillo. | Recursos y expediente «LEO Y EL CAFÉ». |
| ◆11 | **Garaje del director** | Trastero del sótano | Llave de su auto, que está en la sala de pánico (◆2). | Expediente «BATTLE CITY» y un final alternativo breve (opcional). |
| ◆12 | **Cuarto del vigilante nocturno** | Tras las taquillas de la 110 | Una taquilla sin fondo (linterna). | Momo, munición y una nota sobre los 3 módulos. |

**Reglas de diseño de los secretos:**
- **Nunca están en la ruta crítica.** Ningún secreto es obligatorio para terminar.
- **Siempre se pueden deducir:** cada uno tiene una pista visual con la linterna o una pista escrita en una nota o en otra sala.
- **La recompensa merece el esfuerzo:** mejoras permanentes, lore central o atajos, no solo munición.
- **Los 6 expedientes actuales se reparten** por los secretos ◆1, ◆3, ◆5, ◆8, ◆10 y ◆11. El desbloqueo del uniforme RPD se mantiene.
- **Contador nuevo:** «Salas secretas 7/12» en el resumen final. **Encontrarlas todas** desbloquea un extra en el perfil, por ejemplo el plano completo con notas del desarrollador o un traje.

---

## 6. Variedad visual: kits de mobiliario

Para que **ninguna oficina se parezca a otra**, el generador no dibuja cajas: coloca **kits de mobiliario por tipo de sala**, combinando los sprites que ya tenemos (`spr_f2_*`) con sprites nuevos sencillos.

| Kit | Elementos | Lo usan |
|---|---|---|
| Despacho | Escritorio en L, sillón, librero, planta, cuadro | 501, 502, 516, 415 |
| Open plan | Islas de 4 cubículos, columnas, impresora | 507, 508, 314 |
| Reunión | Mesa larga, sillas, pantalla, pizarra | 503, 511, 113 |
| Técnico | Racks, bandejas de cable, armarios eléctricos | 401, 411, 412, 419 |
| Clínico | Camillas, biombos, carros, lavabos | 210, 211, 213 |
| Laboratorio | Mesas con campana, cámaras, estantes de muestras | 201, 203, 206 |
| Archivo | Estanterías, cajas, escaleras móviles | 306, 307, 309 |
| Servicio | Lavabos, cubículos, taquillas, bancos | baños y vestuarios |
| Comedor | Mesas largas, bandejas, línea de autoservicio | 101, 102 |
| Ocio | Futbolín, recreativa, sofás, máquinas de gimnasio | 512, 217 |

**Además, cada sala tiene 1–3 «detalles narrativos» únicos**, como la taza de Leo, los maniquíes con *post-its* o la pantalla congelada. Son los que hacen memorable cada espacio.

**Desorden procedural** (determinista: siempre igual en la misma sala): papeles, sillas volcadas, sangre y cables. Ya existe un sistema así (`tlc_f2_blood`); se amplía.

---

## 7. Progresión completa (ruta crítica, bucles y atajos)

```
P5  501 Oficina Alan ─hack─► 507 Open plan ─► 518 ★S1 (linterna, plano) ─► 524 Escalera de servicio ↓
P4  407 Cuarto eléctrico (hack) ─► TARJETA     406 Taller: LLAVE # + destornillador
    401 NOC: ve el monumento + MÓDULO RED      418 ★S2
P3  (tarjeta) 306 Hemeroteca: FUSIBLE   307 Depósito: MÓDULO DATOS   310 Balcón: ve el monumento
    321 A1: desatranca la evacuación (P3⇄P5)
P2  (fusible) 201 Laboratorio (hack): MÓDULO LÓGICA + LLAVE {}   210 Enfermería ─► 215 Cuarentena: PASE
    211 ★S3
P1  (pase) Vestíbulo ─► abre A2 (P1⇄P2)   Recepción: LLAVE ;   109 CCTV: indica el módulo que falte
    MONUMENTO + 3 módulos ─► Sótano ─► ★S4 ─► LEO ─► Plaza 17 ─► Epílogo
```

| Llave | Dónde está | Abre (todo opcional) |
|---|---|---|
| `#` | 406 Taller P4 | 404 Almacén P4 · 314 Contabilidad P3 · 205 Sala de pruebas P2 |
| `{ }` | 201 Laboratorio P2 | 521 Dirección P5 · 312 Juntas P3 |
| `;` | Recepción P1 | 511 Lovelace P5 · 409 Vestuarios P4 · 105 Auditorio P1 |

**Atajos:**
- A1: evacuación P3⇄P5.
- A2: escalera mecánica P1⇄P2.
- A3: persiana del atrio P3⇄P2.
- ◆4: conducto en P4 (secreto).
- ◆9: pasaje bajo el escenario en P1 (secreto).
- Montacargas sótano⇄P4: el último atajo.

---

## 8. Salas seguras (sin cambios respecto a v2.0)

| # | Sala | Piso |
|---|---|---|
| S1 | 518 Cuarto de seguridad | P5 |
| S2 | 418 Oficina del turno de TI | P4 |
| S3 | 211 Consultorio médico | P2 |
| S4 | Garita del parqueadero | Sótano |

**Reglas:**
- Cada una es una room propia de 320×176, con una sola puerta.
- Los enemigos no entran nunca.
- **No hay salas seguras en P3 ni en P1.**
- Guardar no cura.
- El disco de respaldo, en Difícil y Profesional, queda pendiente de tu decisión.

Con los pisos más grandes, **la distancia entre salas seguras crece**. Para compensar sin regalar nada, cada sala segura está a un desvío corto de la ruta crítica, y los atajos acortan la vuelta a ellas cuando hace falta.

---

## 9. Implementación (impacto técnico)

1. **Mapas en texto** (`mapas/p5_oeste.txt`, etc.), con leyenda de muros, puertas numeradas, kits y marcadores. **Un archivo por ala.**
2. **Generador** `tools/generar_mapas.py`, que produce:
   - las rooms `.yy`, con los muros unidos en rectángulos (menos instancias);
   - los datos del mapa (`scr_tlc_mapa_datos.gml`);
   - el **plano dibujado** del diario a partir de los mismos datos.
3. **Validador** `tools/test_mapa_v2.py`, que comprueba:
   - el orden de llaves (BFS);
   - que no haya bloqueos sin salida;
   - que los secretos no estén en la ruta crítica;
   - que no haya enemigos en las salas seguras;
   - que todas las puertas tengan vuelta.
4. **Rendimiento en rooms grandes:**
   - **una rejilla de navegación compartida por room**, en vez de una por enemigo;
   - los enemigos lejos de la cámara se desactivan;
   - los rayos de la linterna se limitan a su alcance.
5. **Código que cambia:**
   - la generación de objetos y enemigos pasa a leer los datos;
   - las salas seguras se definen por room;
   - **guardado versión 4** (las partidas de la 0.57.x dejan de ser compatibles);
   - mapa del diario dibujado, con salas en rojo (quedan objetos) o azul (vacías);
   - contador de salas secretas.
6. **Se mantiene:**
   - prólogo y epílogo;
   - hackeos, combate e IA;
   - inventario y perfil;
   - sprites provisionales;
   - la narrativa canónica.

| Fase | Contenido | Comprobable |
|---|---|---|
| M1 | Generador y validador. **P5 completa (24 espacios)** con S1 y los secretos ◆1 y ◆2. | P5 jugable en GameMaker: recorrido, guardado y secretos. |
| M2 | P4 y P3, con A1 y los secretos ◆3 a ◆6. | P5 → P3 con S1 y S2. |
| M3 | P2 y P1: atrio, monumento, módulos, A2/A3 y los secretos ◆7 a ◆10 y ◆12. | Ruta crítica completa hasta el sótano. |
| M4 | Sótano, Leo, llaves con símbolo y ◆11. | **Campaña completa (0.60).** |
| M5 | Plano dibujado, kits de mobiliario nuevos, iluminación por piso y discos de respaldo. | Pulido. |

> **Esfuerzo:** con unos 118 espacios, es el trabajo más grande del proyecto. M1 sirve de prueba: si P5 se siente bien en GameMaker, el resto sigue la misma receta. Si el plazo académico aprieta, **se puede recortar a unos 14 espacios por piso sin tocar la estructura** (anillo, núcleo, atrio, módulos y secretos).

---

## 10. Decisiones pendientes

1. **¿Apruebas la v2.1** (escala, pasillos, catálogo y secretos) para empezar M1?
2. **Disco de respaldo** en Difícil y Profesional: ¿sí o no?
3. **Baúl compartido** entre salas seguras: ¿sí o no?
4. **Leo como perseguidor** antes del final (fase posterior): ¿sí o no?
5. **Nombre de la empresa.**
6. **¿Tienes fecha de entrega académica?** Me sirve para decidir si conviene la versión recortada de unos 14 espacios por piso.

> **Respuestas del usuario (2 de noviembre de 2026):**
> 1. v2.1 aprobada.
> 2. Disco de respaldo: **sí**.
> 3. Baúl: **sí**.
> 4. Perseguidor: **no**.
> 5. Empresa: **LabGit**.
> 6. Plazo: **una semana** (hasta el 9 de noviembre aproximadamente).

---

## 11. Notas de implementación

### M1 (0.58, P5)

- **Cada piso es UNA room continua**, no tres alas separadas. Las alas siguen existiendo como zonas dentro del piso, pero sin cortes de carga entre ellas. Es más sencillo de generar y validar, y no partimos a los enemigos entre rooms.
- **Revisión del usuario (M1b):** había demasiadas habitaciones y el piso se volvía monótono.
  - P5 se compacta a **128×58 baldosas (2048×928 px)** y **19 espacios visibles**, más la sala segura y 2 secretos. Las salas son más grandes, los tipos no se repiten y hay un solo open plan.
  - Se añade la terraza 535.
  - Linterna y cuchillo salen de **cajones hackeables en la oficina 501**: tutorial de las 3 modalidades de hackeo.
  - **Numeración implementada:**
    - Norte: 501 Alan · 502 Leo · 510 cocina · 511 Lovelace [;] · 520 antesala (con 522 baño) · 521 dirección [{ }].
    - Centro: 505 copias (◆ primer servidor) · 517 baños · 507 open plan · ascensores · 519 IDF [E] · 518 sala segura · 523 archivo [ARCHIVO].
    - Sur: 513 aula · 514 UX · 512 descanso · 516 jefe · 524 escalera · 535 terraza.
- **Regla para M2–M4, según esta revisión:** **12–16 espacios por piso**, salas grandes y variadas, y cada piso con 1–2 «salas con personalidad» (como la terraza o la sala de descanso).
- **Fuente de verdad:** `tools/mapas/p5.py`. Las rooms y los datos se generan con `tools/generar_mapas.py` y se validan con `tools/test_mapa_v2.py`.
- **Plazo:** con la regla anterior (12–16 espacios por piso), M2–M4 son viables en la semana. Hay que reservar los dos últimos días para la prueba completa, el ejecutable y la documentación académica.

### M2 (0.59, P4 y P3)

- **Núcleo realista**, a petición del usuario. Escalera de evacuación, dos baterías de 3 ascensores enfrentadas y un vestíbulo que cruza de pasillo norte a pasillo sur. Están en las **mismas coordenadas en todos los pisos**, igual que la caja de la escalera de servicio (524). Lo comprueba `test_mapa_runtime`.
- **Contra la repetición: cada piso tiene otra topología.**
  - P5: anillo de pasillos.
  - P4: naves técnicas sin pasillo al oeste y pasarela sobre el vidrio del atrio.
  - P3: balcón alrededor del vacío del atrio.
- **Atrio:** el rectángulo `ATRIO = (8, 23, 54, 12)` es común a P4 (vidrio) y P3 (vacío con barandilla). P2 y P1 deberán respetarlo en M3.
- **Llaves entre pisos:** la llave de hemeroteca de P3 está en P4. El validador las acumula en el orden de la campaña.
- **Adelantado de M3:**
  - llave `{ }` en el laboratorio antiguo (P2);
  - llave `;` en la recepción antigua (P1);
  - despacho del director accesible desde la 521.

### M3 (0.60, P2 y P1)

- **Ruta crítica completa en el mapa nuevo.** La cadena antigua «vigilancia → llave del parqueadero» se sustituye por **el monumento con los 3 módulos** (RED en P4, DATOS en P3, LÓGICA en P2), como se diseñó. Vigilancia 109 muestra los módulos que faltan.
- **Topologías:**
  - P2: galería de espera clínica alrededor del atrio, con salas debajo sin pasillo.
  - P1: gran vestíbulo de doble altura hasta la fachada.
  - Ninguna repite la estructura de P5, P4 o P3.
- **Atajo A2:** escalera mecánica P1 ⇄ P2, que se abre desde P1.
- **Salas seguras:** S1 (P5), S2 (P4), S3 (P2). **S4 (garita del sótano) queda para M4**, junto con el sótano nuevo; hasta entonces el parqueadero es la room antigua.
- **Secretos implementados (6 de 12):** P5 ×2 (primer servidor, sala de pánico), P4 (laboratorio R.P.D.), P3 (bóveda del archivo), P2 (sala de observación) y P1 (cuarto del vigilante).

### M4 (0.61, sótano)

- **Room nueva `rm_sotano`**, para no tocar `rm_parqueadero`, del que dependen dos suites de geometría antiguas.
- **Espacios:** sala técnica bajo el monumento, bombas, parqueadero A, rampa cerrada, vestíbulo de ascensores (núcleo alineado), montacargas, trastero, garaje secreto del director y parqueadero B (Leo y plaza 17).
- **Garita S4:** room aparte con la puerta al parqueadero B, justo antes de Leo.
- **Montacargas P4 ⇄ sótano:** se activa con el monumento («energía auxiliar»).
- **Toda la campaña está en el mapa nuevo.** Las rooms antiguas de exploración quedan fuera de la ruta; su limpieza, en M5.
- **Secretos: 7 de 12** (se añade el garaje del director).


# Decoración sala por sala (v1.1, entrega)

Fecha: 14 de diciembre de 2026. Rama `v1.1`.

La decoración se define en `tools/mapas/decorado.py` y se añade después del amueblado que cada nivel ya tenía (escritorio de Alan, racks, bancos del auditorio, coches...). No se ha quitado nada de lo anterior.

## Cómo se trabaja

- **Editar:** `tools/mapas/decorado.py` (`SALAS` = muebles por sala; `PAREDES` = cuadros, relojes, pizarras y rejillas).
- **Revisar:** `py -3.13 tools/revisar_decorado.py` comprueba sala, suelo, margen y puertas.
- **Regenerar:** `py -3.13 tools/generar_mapas.py`, con GameMaker cerrado.
- **Validar:** `py -3.13 tools/run_validation.py` (43 suites).
- **Ver:** `py -3.13 tools/vista_sala.py rm_piso2 2 1 58 47 1` genera `docs/SALA_rm_piso2.png` con el arte real.

## Reglas de la lista (para todas las salas)

1. **Función primero.** Cada sala lleva los muebles de su uso real: puestos con silla en las oficinas, mesa y sillas en las salas de reuniones, archivadores en los archivos, racks en las salas técnicas, cocina detrás de la barra en las cafeterías.
2. **Contra las paredes.** Lo grande va contra las paredes o como isla central. Siempre queda un paso de al menos una baldosa.
3. **Nunca tapar lo jugable.** Se deja una baldosa de margen alrededor de:
   - notas, objetos, escondites, salidas, cajones y llaves;
   - el inicio y los puntos de llegada de otras salas;
   - el principio y el final de la patrulla de cada infectado.

   También quedan libres la entrada de cada puerta (dos baldosas), la ruta de los infectados de la noche y la arena de Leo en el parqueadero.
4. **Tono por nivel.**

   | Nivel | Tono |
   |---|---|
   | Piso 3 | Ejecutivo: madera, sofás de cuero, plantas, cuadros |
   | Piso 2 | Técnico: racks, cajas, rejillas, extintores |
   | Piso 1 | Oficina de software: puestos, pizarras de código, corcho, cocina. Sin tejido verde ni material biológico |
   | Lobby | Público: kiosco, comedor, sala de clientes, máquinas expendedoras |
   | Sótano | Parqueadero: contenedores, barriles, conos y neumáticos solo en los bordes |

5. **La oficina de Alan** sigue tranquila: sin sangre y sin desorden.
6. **Sin cambios de arte.** Solo se usan muebles y objetos que ya existen en el proyecto (`spr_tlc_mueble`, `spr_tlc_ref`, `spr_tlc_pared`).

## Piso 3: Dirección y desarrollo (`rm_piso3`)

| Sala | Evaluación | Decoración añadida | Debe quedar libre |
|---|---|---|---|
| Oficina de Alan (OFA) | Tenía el escritorio y los cajones; el resto, vacío | Sofá de cuero, lámpara de pie, planta | Escritorio, PC, cajones, puerta oeste, expediente BATTLE CITY |
| Leo / prof. Montes (OFB) | Vacía | Puesto con silla, cafetera y nevera de Leo, sofá pequeño con mesita, papelera | Notas de Leo y Montes, Momo, expediente LEO Y EL CAFE, puerta sur |
| Archivo de proyectos (OFC) | Vacío | Archivadores en la pared norte, estantería, cajas | Planos, nota del aula, disco, Momo, cajón, llave de vigilancia |
| Cuarto de seguridad (OFD) | Vacío | Monitores de CCTV, silla, taquillas, archivador | Pistola, balas, nota del jefe, entrada a la sala segura |
| Sala de juntas (JUN) | Vacía | Mesa de reuniones central con 7 sillas, aparador, 2 plantas, fuente de agua; 2 cuadros en la pared | Pizarra, notas de Zapata y Bermón, balas, patrulla del infectado |
| Presidencia (PRE) | Vacía | Escritorio con sillón, zona de sofá con mesa de cristal y sillón, librería, acuario, 2 plantas, cuadro | Agenda, nota de A. Orozco, módulo de red, Momo, cajón, 2 puertas |
| Antesala del director (DES) | Vacía | Mesa de secretaría con silla, sofá de espera con mesita, planta, archivador; cuadro y reloj | Linterna, nota y entrada al despacho, puerta sur |
| Plaza de ascensores (PLZ) | Logo y jardineras | 2 papeleras | Ascensor, patrulla |
| Terraza (TER) | Mesas redondas y jardineras | 4 sillas de terraza | Botiquín, Momo, patrulla |
| Baños H / M (BAH, BAM) | Inodoros y lavabos | 3 urinarios, papeleras, escoba | Vendas, batería, escondites |
| Pasillos (TE, TO_N) | Vacíos | Máquinas de café y snacks, planta | Rutas de la noche, Momo |
| Sala segura S1 | Ya amueblada | Planta, nevera, lámpara, papelera | Portátil de guardado, baúl, sofá |

## Piso 2: Infraestructura y archivo (`rm_piso2`)

| Sala | Evaluación | Decoración añadida | Debe quedar libre |
|---|---|---|---|
| Centro de operaciones (NOC) | Dos consolas | 2 sillas, rack | Escopeta, cartuchos, notas, Momo, puerta |
| Cuadro eléctrico (CEL) | Solo el cuadro | Cajas, extintor, caja de madera; rejilla en la pared | El cuadro (fusible) |
| Despacho del administrador (SYS) | Escritorio | Estantería, planta, papelera | Nota, cajón, puerta |
| Sala de baterías (UPS) | Cajas | Bancada de baterías (rack), extintor, barril | Puerta |
| Depósito (DEP) | Estante | Cajas de cartón y plástico, cubo | Puerta |
| Archivo general (ARN) | Estanterías | Archivador lateral, cajas, estantería | Fusible, escondite, Momo, patrulla |
| Telecomunicaciones (TEL) | Dos racks | Rack lateral, ventilador, caja, extintor; rejilla | Puerta |
| Centro de respaldo (RES) | Tres filas de racks | Ordenador, ventilador; rejillas | Nota de Tabares, Momo, patrulla |
| Almacén (ALM) | Cajas | Más cajas, palé, caja y barril | Llave de la hemeroteca, balas, cajón |
| Taller (TAL) | Banco de taller | Estante de herramientas, neumático, barril, caja; rejilla | Llave numeral, batería, diario, patrulla |
| Jaula de racks (SRV) | Completa (racks y malla) | Sin cambios | Módulo de datos, tarjeta, escondite |
| Lab. de sistemas operativos (LSO) | Vacío | 3 mesas de laboratorio con 2 sillas; 2 pizarras de código | Vendas, nota de Uribe |
| Cuarto de cintas (CIN) | Racks | 2 cajas de plástico | Kit, disco, notas, expediente HELLO WORLD |
| Depósito de equipos (DEQ) | Cajas | Cajas, cajas rotas, monitor viejo | Patrulla |
| Innovación (PRO) | Vacía | 2 puestos con silla, planta, estantería, sofá; corcho | Nota de Palacios |
| Cuarto de seguridad (SEG) | Vacío | CCTV, silla, taquillas, archivador; reloj | Entrada a la sala segura |
| Sala segura | Ya amueblada | Planta, nevera, lámpara, papelera | Guardado, baúl, sofá |

## Piso 1: Desarrollo de software (`rm_piso1`), sin tejido verde

| Sala | Evaluación | Decoración añadida | Debe quedar libre |
|---|---|---|---|
| Open space (OPS) | 6 escritorios sin sillas | 5 sillas, impresora, fuente de agua | Módulo de lógica, escondite, Momo, patrulla |
| Cuarto de material (MAT) | Estante | 2 cajas | Batería, Momo, expediente EL ULTIMO COMPILADOR |
| Cubículos 1, 2 y 4 | Escritorio sin silla | Silla en cada uno (el 3 tiene escondite) | Escondite del cubículo 3 |
| Auditorio (AUD) | Pantalla y bancos | Altavoz | Nota de Valencia, Momo, cajón |
| Sala de demos (DEM) | Pantalla y mesa | 3 sillas; pizarra de código | Kit, disco, diario técnico 2 |
| Cafetería (COC) | Barra y mesas | Cafetera, microondas y nevera tras la barra; 2 máquinas expendedoras; 5 sillas; planta; reloj | Balas, escondite, patrulla |
| QA y pruebas (QA) | 4 escritorios | 2 sillas, estantería; pizarra de código | Llave del estudio, botiquín |
| Mesa de ayuda (AYU) | 2 filas de puestos | 3 sillas, fuente, planta; corcho | Ticket, patrulla |
| Sala de descanso (DSC) | Sofás y mesa | Recreativa, máquina de café, nevera, planta; reloj | Vendas, diario técnico 3, patrulla |
| Prototipos de hardware (PRT) | Mesa larga | Estante de pared, ordenador, caja; pizarra de código | Diario técnico 4, nota de M. Orozco, Momo |
| Laboratorio de I+D (IDL) | Racks | 2 ordenadores y un monitor (informática, sin tubos de laboratorio) | Nota de Duque, Momo, expediente PROYECTO R.P.D. |
| Sala Scrum (SCR) | Mesa | 2 sillas, planta, estantería; corcho | Cartuchos, cajón |
| Cuarto de seguridad (SEG) | Vacío | CCTV, silla, taquillas, archivador; reloj | Entrada a la sala segura |
| Sala segura | Ya amueblada | Planta, nevera, lámpara, papelera | Guardado, baúl, sofá |

## Lobby / planta baja (`rm_lobby`)

| Sala | Evaluación | Decoración añadida | Debe quedar libre |
|---|---|---|---|
| Kiosco (KIO) | Estante y mostrador | Expendedora de snacks, revistas, caja, mochila | Vendas, cajón |
| Seguridad física (SFI) | Consola y cajas | Silla, taquillas, armario | Magnum, balas, nota de Sepúlveda |
| Cuarto del vigilante (secreto) | Cajas | Mochila, lámpara | Nota y balas del vigilante |
| Comedor (COM) | 4 mesas y mostrador | 10 sillas, cocina tras el mostrador (neveras, cafetera, microondas), 2 expendedoras, fuente; cuadro y reloj | Escondite, cajón, patrulla |
| Auditorio (AUD) | Pantalla y bancos | Altavoz, planta | Llave del bloque, nota de Villegas |
| Sala de clientes (CLI) | Sofá y mesa | 2 sillones, planta, acuario | Balas, nota de Cardona, Momo |
| Barra de café (COF) | Barra y mesas | Cafetera, microondas, nevera, 3 sillas | Informe, balas, vendas, patrulla |
| Recepción (REC) | Mostrador | Silla, teléfono, 2 plantas; reloj | Nota de Sofía, botiquín, escondite |
| Atrio (ATR) | Monumento, jardineras, barricadas | 2 expendedoras y fuente junto a la fachada | Monumento, siete patrullas, cartuchos, balas |
| Vigilancia (VIG) | Monitores y consola | 2 sillas, taquillas; reloj | Nota del CCTV |
| Guardarropa (GUA) | Estante | Taquillas, mochila | Llave punto y coma, escondite |
| Exposiciones (EXP) | Mesa | Planta | Nota, pista de la sala secreta, expediente SIETE MINUTOS |
| Sala de profesores (secreta) | Mesa | 2 estanterías | Libro de los profesores, entrada secreta |

## Sótano / parqueadero (`rm_sotano`) y garita

| Sala | Evaluación | Decoración añadida | Debe quedar libre |
|---|---|---|---|
| Parqueadero norte (PKN) | Coches, bidones, coche de Alan | Contenedor, bolsa, neumático, barril en los bordes | Arena de Leo, coche de Alan, escondite |
| Parqueadero este / sur (PKE, PKS) | Coches y barreras | Cono, barril, contenedor lleno, carrito | Munición, entrada a la garita, patrullas |
| Cuarto de bombas (BOM) | Bancos de taller | 2 barriles | Balas, escondite, cajón, patrulla |
| Sala técnica (TEC) | Equipos CRAC y escalera | Extintor, caja | Subida al lobby, nota, pared secreta, botiquín |
| Garaje del director (secreto) | Coche | Neumático | Nota, AK, Momo |
| Garita (sala segura) | Ya amueblada | Planta, nevera, lámpara, cafetera | Guardado, baúl, disco, sofá |

## Despacho del director (`rm_direccion`)

Ya estaba completo: ventanal, escritorio, sillón, maqueta, columnas, sofá y estanterías. Solo se añaden 2 plantas en las esquinas y una caja en el archivo privado. La alfombra central queda libre para el encuentro con el director.

## Totales

| Nivel | Muebles y objetos añadidos | Decoración de pared añadida |
|---|---|---|
| Piso 3 | 61 | 8 |
| Piso 2 | 55 | 9 |
| Piso 1 | 54 | 8 |
| Lobby | 53 | 4 |
| Sótano | 13 | — |
| Salas seguras | 4 cada una | — |
| Despacho del director | 3 | — |

## Qué falta comprobar en GameMaker

- Que los objetos nuevos se ven bien con la luz y la oscuridad de cada piso.
- Que las colisiones de los muebles sólidos no atascan a Alan ni a los infectados en los pasos estrechos: cafetería, comedor y sala de juntas.
- El validador estático ya garantiza que todo sigue siendo alcanzable.

# The Last Compiler 2D — Documento técnico de la versión 1.1

Complemento técnico de `docs/DISENO_v1_1.md`, pensado para Ingeniería de Software I: cómo está construido el
proyecto, cómo se generan y validan los niveles, qué sistemas se añadieron en la v1.1 y cómo se trabaja con él.

## 1. Estructura del repositorio

| Carpeta | Qué contiene |
|---|---|
| `work/` | El proyecto de GameMaker (`TheLastCompiler2D.yyp`), con `objects/`, `scripts/`, `rooms/`, `sprites/`, `sounds/`… |
| `tools/` | Generadores en Python, vistas de planos y las 43 suites de validación (`run_validation.py`) |
| `tools/mapas/` | **Fuente de verdad de los niveles**: un módulo por nivel y los datos transversales |
| `tools/mapas_v5/` | Planos aprobados (distribución, puertas, plazas) que los módulos de `tools/mapas` importan |
| `docs/` | Diseño, documentación técnica, auditoría, planos (`docs/planos_v5/`) y plan de prueba |

Rama de trabajo: `v1.1`. La etiqueta `v1.0` y la rama `main` conservan la entrega 0.85 sin tocar.

## 2. Niveles dirigidos por datos

Los niveles no se dibujan en el editor de rooms de GameMaker: se describen en Python y se generan.

```
tools/mapas_v5/*_plano.py ─┐
tools/mapas/p5.py, p4.py,  ├─► tools/generar_mapas.py ─┬─► work/rooms/rm_*/rm_*.yy        (tamaño, vistas, instancias)
  p3.py, p1.py, sotano.py, │                            ├─► work/scripts/scr_tlc_mapa_datos (zonas, muros, puertas,
  direccion.py             │                            │                                    muebles, luces, elementos…)
tools/mapas/barricadas.py, ┘                            └─► tools/mapas/preview_rm_*.txt   (rejilla en texto)
  decoracion.py, noche.py, escasez.py…
```

En el juego, `tlc_mapa_cargar` (`scr_tlc_mapa`) lee los datos de la room actual al entrar y crea muros, puertas,
elementos, enemigos y la decoración. Un nivel cambia editando su módulo y regenerando; **nunca a mano** en GameMaker.

### 2.1 Rooms de la campaña

| Room | Nivel | Módulo | Plano |
|---|---|---|---|
| `rm_piso3`, `rm_piso3_segura` | Piso 3 (inicio, oficina de Alan) | `tools/mapas/p5.py` | `mapas_v5/p3_fiel.py` |
| `rm_direccion` | Despacho del director (opcional) | `tools/mapas/direccion.py` | — |
| `rm_piso2`, `rm_piso2_segura` | Piso 2 | `tools/mapas/p4.py` | `mapas_v5/p2_plano.py` |
| `rm_piso1`, `rm_piso1_segura` | Piso 1 | `tools/mapas/p3.py` | `mapas_v5/p1_plano.py` |
| `rm_lobby` | Planta baja | `tools/mapas/p1.py` | `mapas_v5/lobby_plano.py` |
| `rm_sotano`, `rm_sotano_segura` | Parqueadero | `tools/mapas/sotano.py` | `mapas_v5/sotano_plano.py` |

Además: `rm_inicio` (título), `rm_prologo` y `rm_final`. Los nombres de los módulos conservan la numeración de la
torre antigua; las rooms ya tienen su nombre real (`tools/consolidar_torre.py`).

### 2.2 Formato de un nivel

Cada nivel es un diccionario con, entre otras, estas claves (coordenadas en baldosas de 16 px salvo que se indique):

| Clave | Contenido |
|---|---|
| `zonas` | `(id, nombre, (x, y, ancho, alto), suelo, secreto)`: cada sala; los muros salen solos alrededor |
| `puertas`, `puertas_v` | Puertas en muros horizontales y verticales: `(zona, x, fila, tipo, llave)`; tipo `normal`, `electronica` (hackeo, `tema_<materia>`) o `llave` |
| `bloques`, `vanos`, `muros_secretos` | Núcleo de ascensores y bloques macizos, huecos entre zonas y paredes falsas |
| `muebles` | `(x, y, ancho, alto, tipo, sólido)`: incluye la malla de la jaula, las barricadas y el monumento |
| `luces` | `(x, y, radio, tipo)`: `aplique`, `led`, `piloto`, `sensor`, `relampago`, `faro`, `fuego`, `emergencia`… |
| `elementos` | En px: salidas, recogibles, notas, escondites, cuadro, monumento, encuentro con Leo, carro |
| `enemigos` | En px: `(clave, x, y, patrulla_x, patrulla_y)` |
| Banderas | `a_mano`, `contorno`, `sin_energia`, `sin_deco_auto`, `abiertas`, `tinte`, `oscuridad`, `lentos`, `plazas`, `leo` |

## 3. Sistemas añadidos en la v1.1

| Sistema | Dónde | Qué hace |
|---|---|---|
| Pantalla y ratón | `tools/pantalla.py`, `scr_tlc_raton`, `scr_tlc_perfil` | Ventana de 1152 × 648 con vista de 384 × 216; ratón en toda la interfaz; pantalla completa (F11) |
| Amenaza | `scr_tlc_mundo`, `obj_infectado`, `tools/mapas/escasez.py` | Velocidades, arremetida, agarre, escasez de munición y curas |
| Vista de sala | `scr_tlc_visual` (`tlc_camara_step`, `tlc_vista_*`) | Solo se ve la habitación en la que está Alan; histéresis en los umbrales |
| Tormenta | `scr_tlc_lluvia` | Lluvia grabada (`snd_tlc_lluvia`, MP3 en streaming) en un emisor con filtro paso bajo LPF2; truenos y relámpagos |
| Zumbido (Piso 2) | `tlc_zumbido_factor/step` | Reduce el radio de los pasos de Alan y el oído de los infectados junto a los servidores |
| Sensores (Piso 1) | `tlc_sensor_step/nivel/factor` | Luces que se encienden al moverse cerca; amplían la visión de los infectados |
| Fachada (lobby) | `tlc_lluvia_fachada` | Más lluvia y menos filtro cerca del cristal |
| Infectados lentos | clave `lentos`, `obj_infectado` | Multiplica su velocidad en el lobby (0,7) |
| Plazas y Leo | `tlc_mapa_plazas`, clave `leo` | Plazas numeradas del parqueadero; Leo aparece donde dice el mapa |
| Barricadas | `tools/mapas/barricadas.py`, muebles `barricada` y `barricada_hormigon` | Sólidas; cortan o estrechan pasillos |
| Jaula y reja | mueble `malla`, puerta `llave` con `energia_servidores`, elemento `cuadro` | La reja abre con el fusible en el cuadro |
| Ambiente | `generar_sonidos_extra.py`, `tlc_goteo_step` | Clic de sensores, reja, eco de pasos y goteo |
| Migración | `scr_tlc_guardado` (`tlc_save_migrar`) | Las partidas con nombres de rooms antiguos cargan con los nuevos |
| Leo antes del final | `scr_tlc_cine` (`tlc_leo_presagios_step`, cinemática `camaras_lobby`), `obj_tlc_elemento` | Mensaje, pañuelo, grito, cámara del lobby y gruñido; una vez por partida |
| Rango del final | `scr_tlc_diario` (`tlc_rango`, `tlc_rango_hackeos`, `tlc_resumen_final`), `scr_tlc_prologo`, perfil | Tiempo y guardados en `global.super`; hackeos contados desde el estado de puertas y cajones; mejor rango en el perfil |
| Hackeos con presión | clave `presion` del mapa, `tlc_mapa_presion`, `tlc_presion_*` (`scr_tlc_interaccion`) | Reloj por dificultad, pasos y gemido, barra en la terminal y llegada del infectado |

## 4. Generadores

| Herramienta | Genera |
|---|---|
| `tools/generar_mapas.py` | Rooms y `scr_tlc_mapa_datos` desde `tools/mapas` |
| `tools/generar_hackeos.py` | `scr_tlc_banco` (460 retos) desde `tools/hackeos/malla.py` |
| `tools/generar_sonidos_extra.py` | Sonidos procedurales (truenos, zumbido, sensores, reja, eco, gota, sustos…) |
| `tools/agregar_lluvia.py` | `snd_tlc_lluvia` desde la grabación MP3 |
| `tools/generar_puertas_v.py`, `generar_ambiente.py`, `generar_muebles.py`, `generar_objetos.py`… | Sprites |
| `tools/vista_plano_piso.py` | Planos en PNG (`docs/planos_v5/`); con un nombre `rm_*` dibuja la room del juego y comprueba el recorrido |
| `tools/consolidar_torre.py` | Una vez: quitó `rm_p2` y renombró las rooms |

**No ejecutar `tools/generate_audio.py`** sobre el proyecto: reescribe el `.yyp` y los `.yy` de sonido en un formato antiguo.

## 5. Validación

`py -3.13 tools/run_validation.py` ejecuta las 43 suites (Python y Node; las de Node ejecutan el GML real con funciones
simuladas). Son pruebas estáticas y de dominio: **no sustituyen jugar en GameMaker**. Las principales:

| Suite | Comprueba |
|---|---|
| `test_mapa_v2.py` | Cada nivel: muros, puertas libres, alcance de todas las zonas y elementos con las llaves disponibles, patrullas, llaves conseguibles en pisos en uso, idas y vueltas entre rooms, Momo únicos |
| `test_mapa_runtime.cjs` | Datos generados en tiempo de ejecución: núcleo común, enlaces de la campaña, jaula, barricadas, plazas, Leo, migración de partidas |
| `test_lluvia.cjs` | Tormenta, vista de sala, zumbido, sensores, fachada y goteo |
| `test_diario.cjs` | Etapas, objetivos y pistas de cada room |
| `test_hacks.cjs`, `test_profesores.cjs` | Banco de hackeos, materias por piso y por profesor |
| `test_audio*.py`, `test_audio.cjs` | 39 sonidos: formato, duración, cabeceras y reproducción |
| `test_sentidos.cjs`, `test_amenaza.cjs` | Detección (vista, oído, luz, sensores), velocidades y agarre |

## 6. Cómo trabajar con el proyecto

1. **Cerrar GameMaker** antes de tocar el `.yyp` (registrar sonidos o rooms, consolidar).
2. Editar los datos (`tools/mapas/…`) y regenerar: `py -3.13 tools/generar_mapas.py`.
3. Validar: `py -3.13 tools/run_validation.py` (43/43).
4. Ver el nivel: `py -3.13 tools/vista_plano_piso.py rm_piso2`.
5. Abrir GameMaker: si pregunta por cambios en disco, **Recargar** (nunca Guardar); al salir, **no** guardar.
6. Probar en GameMaker y hacer un commit por paso, en la rama `v1.1`.

## 7. Registro de cambios de la v1.1

| Fecha | Cambio |
|---|---|
| 22 nov | Auditoría de la v1 y plan por fases. Pantalla como la v2 y ratón en la interfaz. La amenaza (velocidades, agarre, escasez, sustos con consecuencia). Fases 1 y 2 probadas en GameMaker |
| 22-23 nov | Ambiente de la 0.86 fusionado (muros 3/4, oscuridad verde azulada); luces de la v2; fuera las 21 rooms antiguas; P5 a oscuras, paleta por piso y sangre con sentido |
| 23 nov | Tormenta, vista de habitación y propuesta de torre de 3 pisos |
| 24 nov | Piso 3 fiel al plano del usuario; puertas en muros verticales; revisión tras jugarlo (puertas coherentes, plaza abierta, oficinas vacías); lluvia grabada; pantalla completa |
| 25 nov | Piso 2 (infraestructura, zumbido) y Piso 1 (oficina de software, sensores), con varias rondas de planos hasta la jaula de racks |
| 30 nov | Lobby (atrio, fachada de vidrio, infectados lentos); la llave { } vuelve a ser alcanzable |
| 2 dic | Parqueadero según la referencia del usuario; consolidación (rooms renombradas, `rm_p2` fuera, migración de partidas, textos); barricadas |
| 3 dic | Ambiente propio de cada nivel; documentación de la v1.1; limpieza de notas y restos de la torre antigua |
| 9 dic | Leo antes del final: mensaje, pañuelo, grito, cámara del lobby y gruñido. Rango del final. Hackeos con presión |
| 9 dic | Prueba en GameMaker de las novedades (sensores, grito de Leo, hackeo con presión en QA, cámara del lobby, carro y rango). Corregido: partidas antiguas rechazadas por infectados del P2 quitado, cámara de Leo después de vencerlo y maquetación de la pantalla de rango |
| 9 dic | Prueba completa (Piso 3 entero, mitad del Piso 2, guardar y cargar tras cerrar el juego). Corregidos: nombre de la llave de vigilancia al recogerla, textos que aún nombraban la torre antigua (módulos «atrio de P1», salida de la sala segura y plano «P5», despacho «(P5)», monumento y pausa) y texto recortado en el panel de guardado |
| 9 dic | Prueba completa hasta el título (Piso 2, Piso 1, lobby, sótano, muerte y reintento contra Leo, carro, final, rango A y vuelta al título). Corregidos: el reintento contra Leo o el director volvía a mostrar la cinemática completa tras cargar al morir (ahora se recuerda en la sesión, `global.cines_sesion`) y la nota de CCTV pedía módulos con el monumento ya activo |
| 9 dic | Pulido tras la prueba: la partida de la garita se llama «Garita del parqueadero» y las demás «Sala segura / Piso N»; el fusible se llama igual al recogerlo y en el inventario; Leo ruge un segundo sin moverse al empezar cada intento; el aviso sube cuando un infectado agarra a Alan; las puertas horizontales cerradas solo ocupan el hueco del muro (`spr_puerta_h_mascara`, de `tools/generar_puertas_v.py`), sin cortar el paso por el pasillo |
| 14 dic | Decoración sala por sala para la entrega (`docs/DECORACION_v1_1.md`): `tools/mapas/decorado.py` añade 255 muebles y objetos y 29 decoraciones de pared sobre lo que ya había, con margen alrededor de puertas, notas, objetos, patrullas y rutas de la noche; `tools/revisar_decorado.py` lo comprueba; `tools/vista_sala.py` vuelve a funcionar sin las láminas originales. La reja de la jaula de racks pasa al lado sur (estaba pegada a la puerta de la sala) |
| 15 dic | HU-19 (SCRUM-24): reaparecer al morir conservando el avance. Room Start guarda el punto de recuperación (`tlc_recuperacion_registrar`: la última sala segura, o la oficina del Piso 3 antes de la primera); en la pantalla de muerte, **C - Reaparecer** (`tlc_reaparecer`) vuelve a ese punto con 50 de salud sin tocar llaves, puertas, objetos ni objetivos. Cargar una ranura sigue disponible. 4 pruebas nuevas en `tools/test_amenaza.cjs` |
| 15 dic | Prueba en GameMaker: segundo recorrido completo sin cierres (HU-25), muerte y reaparición en los cinco niveles (HU-19), decoración y reja del Piso 2. Todo correcto |

El detalle de cada paso está en los mensajes de commit (`git log v1.0..v1.1`).

## 8. Limitaciones conocidas

- La prueba completa de principio a fin en GameMaker se hizo dos veces (9 y 15 de diciembre), siguiendo `docs/PRUEBA_COMPLETA_v1_1.md`.
- La decoración (`docs/DECORACION_v1_1.md`) solo se ha comprobado con el validador y las vistas previas; falta verla en GameMaker.
- Las imágenes de la torre antigua (`docs/PLANO_rm_p*.png`, `SALA_*`, `VISTA_*`) se conservan porque las citan los
  registros de cambios de `docs/historial/`.
- Los módulos de `tools/mapas` conservan la numeración antigua (`p5.py` es el Piso 3).

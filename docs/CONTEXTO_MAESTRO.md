# CONTEXTO MAESTRO — THE LAST COMPILER 2D

Actualizado: **2 de noviembre de 2026**. Documento de transferencia entre ChatGPT Work, Claude Code y otros asistentes. Recoge contexto conversacional recuperable y el paquete **v0.57** realmente disponible. No equivale a exportación literal de cada mensaje de ChatGPT ni a garantía de compilación.

## 1. Identidad, finalidad y restricciones

- Proyecto: **The Last Compiler 2D**.
- Motor: **GameMaker**, scripts en **GML**, estructura nativa `.yyp`, `.yy`, sprites, rooms, scripts.
- Uso: entrega académica de **Diseño y Desarrollo de Videojuegos** y **Ingeniería de Software I** (esta última con ERS separado del GDD).
- Género: horror/supervivencia 2D top-down pixel art, exploración de una empresa afectada por un brote, puzles educativos de programación y lógica, tensión ambiental y enemigos.
- Metas didácticas: integrar fundamentos de programación, pensamiento lógico y resolución de problemas como decisiones de juego; no limitarlo a un cuestionario aislado.
- Visión: juego coherente, creíble, completo, con estándares de presentación altos, pero **jugable a tiempo antes de priorizar arte final**.
- Hay que preservar la historia y base ya desarrolladas, no rehacer el proyecto desde cero.

## 2. Cambio de rumbo más reciente (clave)

- Se experimentó con animación modular de torso/piernas/brazos y personajes rediseñados. La visualización resultó insatisfactoria.
- Hubo un prototipo separado de revisión de Alan cuya room `.yy` dio error por campo `frozen` faltante; en otra apertura se observaron animaciones incorrectas.
- El usuario decidió **posponer personajes y animaciones hasta el final**, recuperar los sprites antiguos para evitar regresiones y **completar la campaña primero**.
- Resultado v0.57: personaje renderizado con sprites completos de la 0.50, 36 sprites restaurados; armas como superposición visual sencilla; locomoción sincronizada con desplazamiento real; máscara de colisión independiente; las funciones modulares permanecen pero no definen el dibujo activo. Arranque desde campaña ordinaria, no `rm_revision_alan`.
- Esta elección es una restricción explícita y tiene prioridad sobre planes antiguos de arreglar la animación primero.

## 3. Historia y tono

**Personajes canónicos:** Alan (protagonista), Sofía (esposa), Leo (mejor amigo carismático de Alan, posteriormente infectado y encuentro final). Mantener estos nombres. Versiones tempranas con Elena o Zane no son la historia actual.

**Secuencia existente / deseada:**

1. **07:00, casa:** Alan y Sofía conversan antes del trabajo; relación afectuosa, cotidiana y cercana, con promesa de regresar.
2. **Viaje en automóvil:** radio informa incidentes, ambulancias y restricciones, mientras Alan se dirige a la empresa.
3. **Parqueadero y lobby:** Alan estaciona y conversa con Leo, su mejor amigo; se conoce el edificio y su rutina.
4. **08:00, planta 5:** Alan llega a la oficina y comienza su jornada.
5. **15:00 aprox.:** señales del brote, aviso de Leo, bloqueo del edificio, último mensaje de Sofía; Alan busca salir.
6. **Exploración principal:** oficinas, escaleras, áreas técnicas, cuarentena, vigilancia y accesos por varios pisos. A través de hackeos, llaves y supervivencia se alcanza el parqueadero.
7. **Final:** encuentro con Leo ya infectado y salida en coche.
8. **Epílogo:** Alan regresa con Sofía; desenlace en casa, no equivale a resolver la crisis general.

El código fuente actual de las líneas narrativas está en `work/scripts/scr_tlc_prologo/scr_tlc_prologo.gml`, además de `scr_tlc_casa`, `scr_tlc_lobby`, `scr_tlc_diario`. La escena puede ser interactiva y también utilizar textos; no asumir que hay animaciones cinematográficas dedicadas a cada gesto.

## 4. Entorno y decisiones de experiencia

- Perspectiva cenital/top-down, habitación base 640×352 y estética pixel-art de empresa, con iluminación oscura gradual.
- Referencia de principios de diseño de espacios: edificio creíble, natural, con rutas que se cruzan, conexiones/atajos y retrocesos útiles; inspiración en survival horror de exploración, **sin copiar un mapa ajeno**.
- Organización objetivo: **cinco pisos y parqueadero** (empresa modular). Hay 20 sectores de exploración registrados en v0.57, no necesariamente 20 mapas diferentes o definitivos.
- Linterna independiente de dirección de movimiento, gobernada por puntero del mouse; batería limitada por dificultad según parámetros reales de código.
- Enemigos: variedad de percepción por visión, luz, proximidad y sonido, patrullaje y persecución. Algunos se pueden evadir; refugios y escondites son parte del diseño.
- Objetos para ocultarse: escritorios, armarios, estanterías o puntos concretos. No requiere animaciones de ocultación complejas.
- No confundir dificultad con aumentar números indiscriminadamente: progresión y economía de recursos se deben probar jugando.

## 5. Mecánicas y controles actuales

**Lo que el código describe (sujeto a validación en GameMaker):**

- WASD: movimiento; Shift+WASD: movimiento silencioso.
- Mouse: orientar linterna/ataque. F: encender/apagar linterna.
- E: interacción, puertas, objetos, escondites.
- I: inventario (12 espacios), flechas y Enter para utilizar, O para ordenar.
- M: mapa, requiere obtener el plano; J: diario y objetivo; H: ayuda/controles.
- Esc: pausar/cerrar interfaz; prólogo: Enter/espacio avanzar y Tab abrir confirmación de omisión.
- Menú: Nueva partida, cargar, extras/créditos y dificultades. La v0.57 empieza desde el flujo normal de campaña.
- Existen sistemas de ataque y recarga implementados en el videojuego, pero su balance y su representación artística están pendientes de validación.

**Tres tipos de puerta:** normal de apertura/cierre; electrónica con reto de lógica/programación; llave física encontrada en mobiliario/contenedores. Los retos y desbloqueos deben persistir en la partida. Tras desbloquear una puerta electrónica, el reto no debe repetirse cada vez que se vuelve a ella.

**Hackeos educativos:**
- Elegir la respuesta entre opciones.
- Ordenar instrucciones/bloques.
- Introducir respuesta escrita en una terminal.
- Banco aleatorio de 18 desafíos sin repeticiones hasta agotar bolsa, más 3 asignaciones fijas por sala (documentadas en guía histórica v0.52); comprobar en fuente actual antes de modificar.
- Lecciones vinculadas a condiciones, operadores lógicos, SQL, pseudocódigo, flujo, auditoría y conceptos de programación. Hay explicaciones y consecuencias en juego de errores.
- Importante: ordenar tres piezas NO es todavía un editor de bloques completamente libre; no venderlo como uno.

**Otros sistemas presentes en código:** estados globales, UI/modal única, mapa/objetivos, coleccionables Momo (20), notas/expedientes (6), desbloqueables, refugios, guardado manual (3 ranuras, con mecanismos de validación y recuperación), muerte/reintento y enemigo secreto del director. Estos sistemas todavía requieren pruebas humanas integradas.

## 6. Estado de implementación: versión provisional 0.57

La entrega `TheLastCompiler2D_Provisional_0_57.zip` está fechada 1/2 de noviembre de 2026 en la biblioteca del proyecto y se obtuvo para esta transferencia. Contiene:

- Proyecto editable `work/TheLastCompiler2D.yyp` y archivos GML/YY.
- Versión importable `TheLastCompiler2D_Provisional_0_57.yyz`.
- Documentos `LEEME_0_57.txt`, `DIAGNOSTICO_0_57.md`.
- Evidencias `docs/VALIDACION_FINAL.json`, `docs/RESTAURACION_057.json`, `docs/CAMBIOS_057.json` y archivos de apoyo.
- Pruebas locales `tools/`.

Inventario confirmado al abrir el ZIP para construir este paquete: **25 directorios de rooms**, **25 directorios de objetos**, **15 directorios de scripts**, **145 directorios de sprites** y **15 sonidos**. El diagnóstico reporta **229 recursos registrados**, 13.401 comprobaciones estructurales y 25 suites locales aprobadas, pero **no prueba corrida real en GameMaker**.

Aspectos encontrados (código presente, ejecución integrada pendiente):

| Área | Estado documentado | Riesgo clave |
|---|---|---|
| Historia | Prólogo en casa, viaje, lobby, oficina, brote, epílogo | Continuidad, decisiones de salto y presentación |
| Campaña | Recorrido P5→pisos inferiores→parqueadero→Leo→carro→epílogo | Bloqueos de rutas, regreso y guardado |
| Empresa | 20 sectores, rutas, llaves, atajos y mobiliario | Orientación, repetición y utilidad de salas |
| Progresión | Tarjeta P3, fusible P2, pase P1, llave parqueadero | Pistas comprensibles, retornos y llaves |
| Hackeos | 18 retos en 3 modalidades y retos fijos | Dificultad progresiva / pedagogía |
| Supervivencia | Inventario, salud, refugios, escondites, dificultades | Economía de recursos y balance |
| Enemigos | IA por sentidos, director y Leo | Colisiones, aviso claro de amenazas, balance |
| Guardados | 3 ranuras, validación, recuperación, perfil | Probar después de cerrar/reabrir en Windows |
| Secretos | 20 Momo, 6 expedientes y trajes | Accesibilidad y pistas |
| Arte | Vuelta a sprites completos provisionales | Animación final y consistencia se aplazan |

No se ha presentado aquí evidencia de que la v0.57 se haya compilado, ejecutado en GameMaker o terminado en una prueba humana. **No inventar resultados.**

## 7. Ruta real de campaña según código de objetivos

Código principal: `work/scripts/scr_tlc_diario/scr_tlc_diario.gml` y `scr_tlc_mundo/scr_tlc_mundo.gml`.

1. Oficina de Alan P5 → Security Room → pasillo → escaleras.
2. Infraestructura P4: localizar **tarjeta de acceso a P3**.
3. Datos/hemeroteca P3: obtener **fusible para P2**. La llave de hemeroteca depende de almacén/mantenimiento P4.
4. Laboratorio/enfermería/cuarentena P2: conseguir **pase hacia P1**.
5. Recepción/vigilancia P1: recuperar **llave de parqueadero**, relacionada con sala de reuniones P5.
6. Parqueadero: iniciar encuentro con **Leo**, luego ir al automóvil en plaza 17.
7. Epílogo y retorno al menú.

Encuentro con el director y múltiples estancias laterales son opcionales; no deben bloquear la ruta crítica. El mapa y los atajos deben ayudar a hacer comprensible el retroceso entre pisos.

## 8. Arquitectura para orientarse

**Objetos principales:** `obj_gestor_partida`, `obj_alan`, `obj_infectado`, `obj_leo_jefe`, `obj_director`, `obj_puerta_alan`, `obj_puerta_electronica`, `obj_puerta_llave`, `obj_pc_alan`, `obj_cajon_llave`, `obj_tlc_elemento`, `obj_tlc_luz`, `obj_tlc_obstaculo`, `obj_pared`, `obj_popup_objeto`, `obj_revision_alan` (laboratorio no inicial).

**Scripts importantes:**

- `scr_tlc_estado`: inicialización, `tlc_nueva_partida`, identificación y sincronización de puertas.
- `scr_tlc_interaccion`: selección/interfaz de interacciones, hackeo y puertas.
- `scr_generar_hackeo`: banco de preguntas.
- `scr_tlc_supervivencia`: salud, inventario, recursos, sistemas de combate y otros estados.
- `scr_tlc_mundo`: spawn, tránsito, enemigos y final.
- `scr_tlc_fase2`: catálogo de zonas, dibujado, mapa y auxiliares de animación (algunos no activos en v0.57).
- `scr_tlc_guardado`: ranuras y serialización/validación de partida.
- `scr_tlc_perfil`: recompensas y desbloqueos persistentes.
- `scr_tlc_diario`: objetivos, mapa, guías, expedientes.
- `scr_tlc_prologo`, `scr_tlc_casa`, `scr_tlc_lobby`: narrativa y escenas iniciales.
- `scr_tlc_audio`, `scr_tlc_visual`, `scr_tlc_hud`: ambientación, dibujo general y UI.

**Rooms registradas en el paquete:** `rm_inicio`, `rm_prologo`, `rm_oficina_alan`, `rm_security`, `rm_pasillo`, `rm_escaleras`, `rm_infraestructura`, `rm_datos`, `rm_laboratorio`, `rm_recepcion`, `rm_parqueadero`, `rm_final`, `rm_almacen`, `rm_cafeteria`, `rm_cuarentena`, `rm_direccion`, `rm_enfermeria`, `rm_hemeroteca`, `rm_mantenimiento`, `rm_pruebas`, `rm_reuniones`, `rm_vestuarios`, `rm_vigilancia`, `rm_prototipo`, `rm_revision_alan`.

### Notas de ingeniería

- `obj_gestor_partida` es persistente y tiene responsabilidad de entrada centralizada y estado modal.
- `obj_alan` usa `spr_alan_hitbox` independiente, movimiento normalizado y comprobación de movimiento real.
- `.yy`/`.yyp` son JSON de GameMaker: conservar campos, referencias, formato y estructura esperada.
- `rm_revision_alan` existe para inspección técnica de personaje, no como inicio de campaña.
- La documentación v0.57 identifica restos de implementación modular no usada; evitar suprimirlos sin analizar dependencias.

## 9. Historial de decisiones y problemas

- **Septiembre:** idea de survival horror tecnológico educativo; se comienza desde la base en GameMaker.
- **13-15 octubre:** movimiento, iluminación/linterna, puertas y puzles educativos. Decisión sobre linterna independiente con mouse, enemigos con percepción combinada y escondites sencillos. Se exige persistencia del reto por puerta dentro de una partida.
- **23 octubre:** historia canónica de Sofía y Leo; prompt maestro de campaña de 5 pisos más parqueadero; primera auditoría de la base real, entonces aún prototipo.
- **25-29 octubre:** múltiples entregas incrementales numeradas, incorporación de mapa ampliado y sistemas; documentos de versiones anteriores son históricos.
- **30 octubre:** v0.52 documenta 18 retos, tres tareas de puertas por ubicación; se probaron diferentes diseños de personajes.
- **Final de octubre:** prototipo de animaciones modulares insatisfactorio, error `frozen` en room de revisión al importar una versión, animaciones observadas incorrectas.
- **1-2 noviembre:** v0.57 reconstruida a partir de base 0.56.2 con 36 sprites provisionales de v0.50; campañas y mecánicas preservadas, sin ejecución de GameMaker verificada.
- **Decisión de hoy:** transferir contexto y archivos a Claude para trabajar en paralelo con ChatGPT, priorizar campaña funcional antes del rediseño visual.

## 10. Secuencia de prioridades aprobada

1. **Validar campaña jugable completa** (revisión de recorrido y bugs críticos en GameMaker).
2. Ajustar mapa y orientación (conexiones, señalización, pistas y recorridos).
3. Verificar hackeos educativos, balance de recursos, IA y dificultad.
4. Pulir escenarios, iluminación, sonido y UI.
5. **Revisar sprites/animaciones** al final, personaje por personaje y sin romper juego.
6. Entrega académica: pruebas, documentación, compilación para Windows y evidencias.

## 11. Cómo debe trabajar Claude

- No interpretar la existencia de un `.gml` o un test estático aprobado como prueba de ejecución.
- Primera acción: leer diagnósticos, inspeccionar proyecto y generar listado de bloqueos P0 (crash, softlock, pérdida de progreso), P1 (navegación, guardado, misiones), P2 (claridad/balance), P3 (arte final).
- Mantener el arranque en campaña y gráficos provisionales. No rehacer lo ya estable por criterio estético.
- Si puede editar archivos, trabajar sobre copia/rama y entregar cambios reproducibles; si no, generar parche concreto con rutas y pruebas detalladas.
- Antes de proponer reemplazos, revisar dependencias de GML, recursos `.yy` y referencias de room.
- Ofrecer informes con estado, lista de cambios, validaciones reales, pendientes y siguiente paso; explicar lo suficiente para que el usuario aprenda GameMaker.
- El usuario quiere ahorrar tiempo y evitar preguntas de bajo impacto, sin sacrificar integridad del proyecto.

## 12. Fuentes dentro de este paquete y límites

- `DIAGNOSTICO_0_57.md`: estado y plan más reciente documentado, con lista de pruebas.
- `LEEME_0_57.txt`: instrucciones de importación.
- `referencias_historicas/AUDITORIA_BASE_2026-10-23.md`: diagnóstico de un prototipo mucho más antiguo; NO usarlo para negar mecánicas existentes en 0.57.
- `referencias_historicas/PROMPT_MAESTRO_WORK_TEXTO_RECUPERADO.txt`: texto recuperado de un prompt maestro previo; **la extracción puede no contener todas sus secciones originales** y algunas prioridades antiguas han cambiado.
- `referencias_historicas/HACKEOS_GUIA_0_52_REFERENCIA.txt`: guía histórica de retos; comprobar si código v0.57 coincide antes de afirmar respuestas invariables.
- `docs`/`tools`: informes/pruebas automáticas adjuntas.
- Conversaciones de ChatGPT: el presente documento resume decisiones relevantes, pero **no es una exportación textual de todos los mensajes** ni puede incluir cambios hechos en otra sesión después de esta versión.

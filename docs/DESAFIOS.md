# Desafíos de programación (hackeos)

## 1. Qué es un hackeo y de dónde salen las preguntas

Un **hackeo** es el mecanismo interactivo de diagnóstico que bloquea las cerraduras electrónicas y ciertos cajones de suministro en *The Last Compiler 2D*. Al interactuar con estos elementos (tecla `E` o clic), se despliega la interfaz de **ALAN_OS / ACCESO SEGURO**, donde el jugador debe resolver un reto técnico para habilitar el paso o acceder al contenido.

El motor (`scr_generar_hackeo`) extrae los desafíos de un banco de **460 preguntas** (`scr_tlc_banco`, generado desde `tools/hackeos/malla.py`), estructurado de la siguiente manera:
* **Cobertura académica:** 23 materias de la malla curricular de Administración de Sistemas Informáticos (desde *Fundamentos de programación* en semestre 1 hasta *Gerencia de proyectos tecnológicos* en semestre 9).
* **Filtrado por partida:** Solo aparecen asignaturas correspondientes al rango de semestres (`1..N`) y al nivel de dificultad (`Fácil`, `Normal`, `Difícil`, `Profesional`) elegidos al iniciar la partida, con 5 retos distintos por cada combinación de materia y nivel.
* **Control de repetición:** Dentro de una misma partida se utiliza una bolsa aleatoria por materia y nivel (`global.hack_bolsa`) para evitar que un mismo reto se repita hasta agotar los cinco disponibles. Las puertas asociadas a un profesor priorizan su asignatura, mientras que el resto toma materias afines al piso actual.

## 2. Las tres modalidades

### Elegir la opción correcta
El sistema presenta un enunciado o fragmento lógico y baraja una lista de alternativas (`modo: "seleccion"`) cada vez que se genera el reto mediante la función `tlc_hack_preparar`. El jugador selecciona la respuesta correcta mediante las teclas numéricas (`1` a `n`) o haciendo clic directamente sobre la opción en pantalla.

* **Ejemplo (Cajón de la linterna — Lógica):**
  * **Enunciado:** *"La linterna enciende si hay batería Y el interruptor está activado."*
  * **Opciones:** `bateria || interruptor` / `bateria && interruptor` / `!bateria`
  * **Respuesta correcta:** `bateria && interruptor`, ya que el operador lógico AND (`&&`) exige que ambas condiciones se cumplan simultáneamente para encenderla.

### Ordenar instrucciones
Se muestran los pasos de un algoritmo, procedimiento o secuencia lógica en orden desordenado (`modo: "orden"`). La función `tlc_hack_preparar` baraja los pasos garantizando que nunca aparezcan ya ordenados desde el inicio. El jugador debe ingresar los números de cada paso en la secuencia de ejecución correcta (o hacer clic en ellos en orden), pudiendo corregir su entrada con la tecla `Retroceso` o el botón **Borrar**.

* **Ejemplo (Cajón del cuchillo — Programación):**
  * **Enunciado:** *"Ordena los pasos para abrir el cajón de forma segura."*
  * **Secuencia correcta:** `1. Leer el código del teclado` → `2. Validar el código` → `3. Abrir el cajón` (correspondiente al flujo estándar de entrada, proceso y salida).

### Escribir en la terminal
El jugador debe redactar directamente la salida esperada, expresión o instrucción faltante en una línea de comandos (`modo: "terminal"`, hasta 96 caracteres). Para evitar bloqueos por formato estricto, el evaluador normaliza el texto ignorando mayúsculas, tildes, espacios redundantes y el punto y coma (`;`) final, además de aceptar variantes válidas definidas en el banco (`acepta`).

* **Ejemplo (Cajón de la llave del archivo — Pseudocódigo):**
  * **Enunciado:** *"intentos <- 1; intentos <- intentos + 1. Escribe el valor final de intentos."*
  * **Respuesta correcta:** `2` (la asignación lee el valor inicial `1`, le suma `1` y almacena el resultado en la misma variable).

## 3. Validación, ayudas y desbloqueo

### Validación de respuestas (`tlc_hack_evaluar`)
Al confirmar con `ENTER` o el botón **Validar** en `work/scripts/scr_tlc_interaccion`, la evaluación varía según la modalidad:
* **Elegir:** Compara directamente el número de la opción seleccionada con la respuesta correcta.
* **Ordenar:** Verifica que la secuencia ingresada coincida exactamente con el orden lógico esperado.
* **Terminal:** Aplica `tlc_hack_normalizar` para aceptar la respuesta aunque cambien mayúsculas, tildes, espacios adicionales o el punto y coma (`;`) final. Además, algunas preguntas admiten múltiples variantes válidas registradas en `acepta`.

### Penalizaciones y ayudas al fallar (`tlc_hack_error` y `tlc_hack_simplificar`)
Fallar no bloquea el avance de forma permanente, pero tiene consecuencias sonoras y activa un sistema escalonado de asistencia que se conserva en la cerradura:
* **1.er fallo:** Muestra un aviso de error (e indica el primer paso incorrecto en modalidad de orden).
* **2.º fallo:** Despliega la pista conceptual del ejercicio.
* **3.er fallo:** La pregunta se simplifica automáticamente sin cambiar de enunciado:
  * En **elegir**, se descartan 2 opciones incorrectas.
  * En **ordenar**, el primer paso queda colocado y fijo.
  * En **terminal**, el reto se transforma en selección múltiple con 4 opciones.
* **Desde el 4.º fallo:** Se muestra la solución completa junto con su explicación técnica.
* **Ruido, alarma y repaso:** Cada fallo emite una señal de ruido; a partir del segundo error consecutivo suena una alarma que atrae a los infectados cercanos. Todas las preguntas falladas quedan registradas en **ARCHIVOS → REPASO** del diario para poder estudiarlas más adelante.

### Herramientas especiales y presión
* **Kit de puenteo:** Si el jugador cuenta con este objeto en su inventario, puede presionar la tecla `K` (o el botón en pantalla) para forzar la cerradura sin necesidad de responder.
* **Compendio de los profesores:** Al poseer este documento (`libro_hackeos`), la interfaz muestra directamente la solución de las cerraduras electrónicas.
* **Hackeo con presión:** Algunas puertas críticas (como la de QA) cuentan con un temporizador activo mientras un infectado se aproxima por el pasillo. El tiempo límite depende de la dificultad (`60`, `45`, `35` o `30` segundos) y cada respuesta incorrecta descuenta **5 segundos** del reloj.

### Desbloqueo y persistencia (`tlc_hack_abrir`)
Al acertar el desafío o utilizar un kit de puenteo, la cerradura ejecuta `tlc_hack_abrir`: la puerta queda desbloqueada y abierta, se reproduce el sonido de confirmación (`hack_ok`), se muestra la explicación pedagógica del reto y su estado se guarda junto con la partida. Al regresar a la sala o cargar el guardado, la puerta permanece abierta y conserva el mismo reto asignado.

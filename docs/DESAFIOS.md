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

* **Validación y penalización por fallo:** Al confirmar con `ENTER` o el botón **Validar**, un error no bloquea la puerta de forma permanente, pero emite una señal de ruido que atrae a los infectados cercanos (activando una alarma a partir del segundo fallo consecutivo). En cerraduras **con presión**, un temporizador corre mientras un infectado se aproxima por el pasillo y cada error descuenta **5 segundos** del reloj.
* **Sistema progresivo de ayudas (antibloqueo):** Los intentos fallidos se conservan en la cerradura y escalan automáticamente para asistir al jugador sin cambiar la pregunta:
  1. **1.er fallo:** Aviso de error (o indicación del primer paso incorrecto en modalidad de orden).
  2. **2.º fallo:** Se muestra la pista conceptual asociada al reto.
  3. **3.er fallo:** El reto se simplifica automáticamente (se descartan 2 opciones incorrectas en selección, se fija el primer paso en orden, o se transforma una pregunta escrita en selección múltiple de 4 opciones).
  4. **4.º fallo en adelante:** Se revela la solución correcta junto con su explicación técnica.
* **Herramientas de apoyo y desbloqueo:** El jugador puede omitir el reto usando un **Kit de puenteo** (`K`) si dispone de uno en el inventario, o consultar las respuestas directamente si posee el **Compendio de los profesores** (`libro_hackeos`). Al completar o puentear el desafío, el estado de la cerradura o cajón se sincroniza como abierto (`ACCESO AUTORIZADO`), se muestra la explicación pedagógica del ejercicio y la pregunta queda guardada en la pestaña **ARCHIVOS** del diario para su repaso posterior.

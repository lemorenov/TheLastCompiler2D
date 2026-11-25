"""Malla curricular de Administracion de Sistemas Informaticos (0.73).

Los hackeos salen de las materias de la carrera. Al empezar una partida se elige el semestre N y solo
aparecen preguntas de las materias de los semestres 1..N (en el 9, de todas).

- banco.py conserva el banco original (14 materias, 0.64). De ahi se toman las 11 que estan en la malla.
- Aqui se escriben las 10 materias nuevas y se arman 2 a partir del banco original:
  Sistemas Inteligentes Computacionales (con preguntas de Mineria de datos) y Tendencias en ASI (con Nube).
- Diseno de videojuegos, Mineria de datos y Nube no estan en la malla: quedan en ELECTIVAS, fuera de los hackeos.
Mismo formato que banco.py: S (seleccion, la primera opcion es la correcta), O (ordenar, pasos en orden), T (escribir).
"""
from .banco import S, O, T, TEMAS as BASE

_base = {t['id']: t for t in BASE}


def _q(id_, nivel, i):
    """Pregunta del banco original (para reutilizarla)."""
    return _base[id_]['niveles'][nivel][i]


NUEVAS = {}


def materia(id_, nombre, *niveles):
    NUEVAS[id_] = {'id': id_, 'nombre': nombre, 'niveles': [list(n) for n in niveles]}


# ---------------------------------------------------------------------------------------------
materia('poo', 'Programacion orientada a objetos', [
    S('Que es una clase en POO?', 'Una plantilla para crear objetos', ['Una variable global', 'Un tipo de bucle', 'Un archivo de texto'],
      'Los objetos se crean a partir de ella.', 'La clase define atributos y metodos; los objetos son sus instancias.'),
    S('Como se llama un objeto creado a partir de una clase?', 'Instancia', ['Herencia', 'Interfaz', 'Paquete'],
      'Se instancia.', 'Cada objeto es una instancia de su clase.'),
    O('Ordena la creacion y el uso de un objeto en Java.', ['class Perro { }', 'Perro p = new Perro();', 'p.ladrar();'],
      'Primero la clase, luego el objeto.', 'Se define la clase, se crea la instancia con new y se usan sus metodos.'),
    T('Escribe la palabra clave de Java para crear un objeto.', 'new', 'Tres letras.', 'new reserva memoria y llama al constructor.'),
    T('Que palabra clave de Java hace referencia al objeto actual?', 'this', 'En Python es self.', 'this apunta a la instancia que ejecuta el metodo.'),
], [
    S('Que principio oculta los atributos y expone metodos para usarlos?', 'Encapsulamiento', ['Herencia', 'Polimorfismo', 'Recursion'],
      'Atributos privados, getters y setters.', 'El encapsulamiento protege el estado interno del objeto.'),
    S('Que modificador de acceso permite ver un atributo solo dentro de su clase?', 'private', ['public', 'protected', 'static'],
      'El mas restrictivo.', 'private limita el acceso a la propia clase.'),
    O('Ordena una clase Java con atributo y constructor.',
      ['public class Cuenta {', '    private double saldo;', '    public Cuenta(double s) { saldo = s; }', '}'],
      'Los atributos van antes del constructor.', 'Clase, atributo privado, constructor que lo inicializa y cierre.'),
    T('Escribe la palabra clave de Java para que una clase herede de otra.', 'extends', 'Extiende...', 'class Hijo extends Padre establece la herencia.'),
    T('Como se llama el metodo especial que inicializa un objeto al crearlo?', 'constructor', 'En Java se llama como la clase.',
      'El constructor se ejecuta al usar new.', ['el constructor']),
], [
    S('Que principio permite que un mismo metodo se comporte distinto segun el objeto?', 'Polimorfismo',
      ['Encapsulamiento', 'Abstraccion de datos', 'Composicion'], 'Muchas formas.',
      'Con polimorfismo, una referencia de tipo Padre ejecuta el metodo de la subclase.'),
    S('Que diferencia a una clase abstracta de una interfaz (Java clasico)?', 'La abstracta puede tener atributos y codigo',
      ['La interfaz se puede instanciar', 'La abstracta no tiene metodos', 'No hay diferencia'],
      'Piensa en que puede contener cada una.', 'La clase abstracta mezcla codigo y metodos abstractos; la interfaz es un contrato.'),
    O('Ordena la sobrescritura de un metodo heredado (Java).',
      ['class Gato extends Animal {', '    @Override', '    void sonido() { System.out.println("Miau"); }', '}'],
      '@Override va justo antes del metodo.', 'La subclase redefine el metodo del padre y lo marca con @Override.'),
    T('Escribe la palabra clave de Java para implementar una interfaz.', 'implements', 'No es extends.',
      'class A implements Comparable cumple el contrato de la interfaz.'),
    T('Que imprime?\nclass A { int v = 1; }\nA x = new A(); A y = x; y.v = 5;\nSystem.out.println(x.v);', '5',
      'x e y apuntan al mismo objeto.', 'Las variables guardan referencias: cambiar y.v cambia el mismo objeto.'),
], [
    S('Que principio dice que una subclase debe poder sustituir a su clase base sin romper nada?', 'Sustitucion de Liskov',
      ['Responsabilidad unica', 'Abierto/cerrado', 'Segregacion de interfaces'], 'La L de SOLID.',
      'Liskov: los subtipos deben respetar el contrato del tipo base.'),
    S('Que relacion modela la frase "un Carro tiene un Motor"?', 'Composicion', ['Herencia', 'Polimorfismo', 'Sobrecarga'],
      'Tiene un, no es un.', 'Tiene-un se modela con composicion; es-un, con herencia.'),
    O('Ordena el patron Singleton en Java.',
      ['private static Config unica;', 'private Config() { }', 'public static Config get() {', '    if (unica == null) unica = new Config(); return unica; }'],
      'Atributo, constructor privado y acceso.', 'Instancia estatica, constructor privado y metodo que la crea una sola vez.'),
    T('Como se llama tener varios metodos con el mismo nombre y distintos parametros? (en ingles)', 'overloading', 'Sobre...',
      'La sobrecarga (overloading) se resuelve por la firma del metodo.', ['sobrecarga']),
    T('Que imprime?\nclass P { String n() { return "P"; } }\nclass H extends P { String n() { return "H"; } }\nP o = new H();\nSystem.out.println(o.n());',
      'H', 'Importa el objeto real, no el tipo de la variable.', 'Enlace dinamico: se ejecuta el metodo de H.'),
])

materia('tao', 'Teoria de la administracion y la organizacion I', [
    S('Quien es considerado el padre de la administracion cientifica?', 'Frederick Taylor', ['Henri Fayol', 'Max Weber', 'Elton Mayo'],
      'Estudio de tiempos y movimientos.', 'Taylor propuso estudiar cientificamente el trabajo para aumentar la eficiencia.'),
    S('Cuales son las funciones del proceso administrativo?', 'Planear, organizar, dirigir y controlar',
      ['Comprar, vender, cobrar y pagar', 'Disenar, programar, probar y desplegar', 'Contratar, capacitar, evaluar y despedir'],
      'P-O-D-C.', 'El proceso administrativo clasico: planear, organizar, dirigir y controlar.'),
    O('Ordena las funciones del proceso administrativo.', ['Planear', 'Organizar', 'Dirigir', 'Controlar'],
      'Primero se fijan objetivos.', 'Se planea, se organizan recursos, se dirige a las personas y se controla el resultado.'),
    T('Escribe el apellido del autor de los 14 principios de la administracion.', 'Fayol', 'Henri ...',
      'Henri Fayol propuso 14 principios, como la unidad de mando.', ['henri fayol']),
    T('Como se llama la representacion grafica de la estructura de una organizacion?', 'organigrama', 'Organi...',
      'El organigrama muestra areas y lineas de autoridad.', ['el organigrama']),
], [
    S('Que principio de Fayol dice que cada empleado recibe ordenes de un solo jefe?', 'Unidad de mando',
      ['Division del trabajo', 'Centralizacion', 'Equidad'], 'Un solo jefe.', 'La unidad de mando evita ordenes contradictorias.'),
    S('Que autor describio la burocracia como modelo ideal de organizacion?', 'Max Weber',
      ['Frederick Taylor', 'Abraham Maslow', 'Peter Drucker'], 'Sociologo aleman.', 'Weber describio la burocracia: reglas, jerarquia e impersonalidad.'),
    O('Ordena la piramide de necesidades de Maslow de la base hacia arriba.', ['Fisiologicas', 'Seguridad', 'Sociales', 'Reconocimiento'],
      'Primero sobrevivir.', 'Fisiologicas, seguridad, sociales, reconocimiento y, en la cima, autorrealizacion.'),
    T('Que experimentos de Elton Mayo dieron origen a la escuela de relaciones humanas? (nombre de la planta)', 'Hawthorne',
      'Western Electric.', 'Los experimentos de Hawthorne mostraron el peso de lo social en la productividad.'),
    T('Como se llama el analisis de Debilidades, Oportunidades, Fortalezas y Amenazas?', 'DOFA', 'Tambien FODA.',
      'El DOFA cruza factores internos y externos.', ['foda', 'swot', 'matriz dofa']),
], [
    S('Que estructura organizacional combina areas funcionales con proyectos?', 'Matricial', ['Lineal', 'Funcional pura', 'Circular'],
      'Dos jefes.', 'En la matricial cada persona responde a su area y a su proyecto.'),
    S('Que teoria de McGregor supone que las personas evitan el trabajo y necesitan control?', 'Teoria X',
      ['Teoria Y', 'Teoria Z', 'Teoria de sistemas'], 'X es la pesimista.', 'Teoria X: control; Teoria Y: autodireccion y compromiso.'),
    O('Ordena el proceso de planeacion estrategica.',
      ['Definir mision y vision', 'Analizar el entorno (DOFA)', 'Formular estrategias', 'Implementar y evaluar'],
      'La mision orienta todo.', 'Mision y vision, diagnostico, estrategia e implementacion con evaluacion.'),
    T('Que teoria ve la organizacion como un conjunto de partes interrelacionadas con su entorno? (teoria de ...)', 'sistemas',
      'Bertalanffy.', 'La teoria de sistemas ve la organizacion como un sistema abierto.', ['teoria de sistemas', 'teoria general de sistemas']),
    T('Cuantos principios de la administracion propuso Fayol?', '14', 'Mas de diez.', 'Fayol propuso 14 principios generales.', ['catorce']),
], [
    S('En la teoria de dos factores de Herzberg, el salario es un factor:', 'Higienico', ['Motivador', 'Estrategico', 'Tactico'],
      'Su ausencia genera insatisfaccion.', 'Los higienicos evitan la insatisfaccion; los motivadores (logro, reconocimiento) motivan.'),
    S('Que principio de Fayol dice que quien tiene autoridad responde por los resultados?', 'Autoridad y responsabilidad',
      ['Unidad de direccion', 'Estabilidad del personal', 'Iniciativa'], 'Van juntas.', 'Quien manda responde por lo que ordena.'),
    O('Ordena los niveles de planeacion de mayor a menor alcance.', ['Estrategico', 'Tactico', 'Operativo'],
      'La alta direccion primero.', 'Estrategico (largo plazo), tactico (areas) y operativo (dia a dia).'),
    T('Escribe el apellido del autor de la administracion por objetivos (APO).', 'Drucker', 'Peter ...',
      'Peter Drucker propuso la administracion por objetivos.', ['peter drucker']),
    T('Completa el principio de Fayol: division del ____.', 'trabajo', 'Especializacion.',
      'La division del trabajo aumenta la especializacion.', ['division del trabajo']),
])

materia('economia', 'Fundamentos de economia', [
    S('Que estudia la economia?', 'Como se asignan recursos escasos', ['Solo el dinero de los bancos', 'La contabilidad de una empresa', 'El clima y las cosechas'],
      'Escasez.', 'La economia estudia la asignacion de recursos escasos entre usos alternativos.'),
    S('Si sube el precio de un bien (lo demas constante), la cantidad demandada:', 'Disminuye', ['Aumenta', 'No cambia', 'Se duplica'],
      'Ley de la demanda.', 'Precio y cantidad demandada se mueven en sentido contrario.'),
    O('Ordena el flujo circular basico de la economia.',
      ['Las familias ofrecen trabajo', 'Las empresas pagan salarios', 'Las familias compran bienes', 'Las empresas reciben ingresos'],
      'Empieza en los factores de produccion.', 'Trabajo a cambio de salarios, y bienes a cambio de gasto.'),
    T('Como se llama el aumento generalizado y sostenido de los precios?', 'inflacion', 'Lo contrario es deflacion.',
      'La inflacion reduce el poder adquisitivo del dinero.', ['la inflacion']),
    T('Escribe la sigla del valor de los bienes y servicios finales producidos en un pais en un periodo.', 'PIB', 'Producto Interno ...',
      'El PIB mide la produccion final de una economia.', ['producto interno bruto']),
], [
    S('Que es el costo de oportunidad?', 'El valor de la mejor alternativa a la que se renuncia',
      ['El precio de compra', 'El costo fijo', 'Un descuento'], 'Elegir es renunciar.', 'Es lo que dejas de ganar con la mejor opcion no elegida.'),
    S('Que ocurre con el precio cuando la demanda supera a la oferta?', 'Tiende a subir', ['Tiende a bajar', 'Se mantiene', 'Se vuelve cero'],
      'Escasez relativa.', 'El exceso de demanda presiona el precio hacia arriba hasta el equilibrio.'),
    O('Ordena el camino a un nuevo equilibrio tras un aumento de la demanda.',
      ['Aumenta la demanda', 'Aparece un exceso de demanda', 'Sube el precio', 'Se alcanza un nuevo equilibrio'],
      'Primero el cambio en la demanda.', 'La demanda sube, falta producto, el precio sube y el mercado se equilibra.'),
    T('Un bien costaba 100 y ahora cuesta 110. En que porcentaje aumento su precio?', '10', '(110 - 100) / 100.',
      '10 / 100 = 10 %.', ['10%', '10 %']),
    T('Como se llama el mercado con un solo vendedor?', 'monopolio', 'Mono = uno.', 'En el monopolio un solo oferente controla el mercado.', ['el monopolio']),
], [
    S('Si el precio sube un 10 % y la cantidad demandada baja un 20 %, la demanda es:', 'Elastica', ['Inelastica', 'Unitaria', 'Perfectamente inelastica'],
      'Elasticidad = 20 / 10.', 'Elasticidad 2 > 1: la cantidad reacciona mas que el precio.'),
    S('Que estudia la macroeconomia?', 'La economia en su conjunto: PIB, inflacion, desempleo',
      ['Una sola empresa', 'Un solo consumidor', 'La contabilidad de costos'], 'Macro = grande.', 'La macroeconomia estudia los agregados nacionales.'),
    O('Ordena el calculo del PIB por el metodo del gasto.', ['Consumo', '+ Inversion', '+ Gasto publico', '+ Exportaciones netas'],
      'C + I + G + XN.', 'PIB = C + I + G + (X - M).'),
    T('El precio sube de 50 a 55 y la cantidad demandada baja de 100 a 90. Elasticidad precio en valor absoluto?', '1',
      '% cantidad / % precio.', '10 % / 10 % = 1: elasticidad unitaria.', ['1.0', '-1']),
    T('Con C = 600, I = 200, G = 150 y exportaciones netas = 50, cual es el PIB?', '1000', 'Suma todo.', '600 + 200 + 150 + 50 = 1000.'),
], [
    S('Que herramienta usa un banco central para reducir la inflacion?', 'Subir la tasa de interes',
      ['Bajar la tasa de interes', 'Imprimir mas dinero', 'Bajar los impuestos'], 'Encarecer el credito.',
      'Subir las tasas encarece el credito y frena la demanda.'),
    S('Que mide el indice de precios al consumidor (IPC)?', 'La variacion del precio de una canasta de bienes',
      ['El empleo', 'La produccion industrial', 'El valor del dolar'], 'Canasta familiar.', 'El IPC sigue el costo de una canasta tipica y mide la inflacion.'),
    O('Ordena el efecto de una politica monetaria expansiva.',
      ['El banco central baja las tasas', 'El credito se abarata', 'Aumentan el consumo y la inversion', 'Crece la demanda agregada'],
      'Empieza en el banco central.', 'Tasas bajas, credito barato, mas gasto y mas demanda.'),
    T('El IPC pasa de 200 a 210 en un periodo. Cual es la inflacion del periodo? (porcentaje)', '5', '(210 - 200) / 200.',
      '10 / 200 = 5 %.', ['5%', '5 %']),
    T('Como se llama la situacion de inflacion alta con estancamiento economico?', 'estanflacion', 'Estancamiento + inflacion.',
      'La estanflacion combina inflacion y bajo crecimiento.', ['la estanflacion']),
])

materia('arqcomp', 'Arquitectura de computadores', [
    S('Que componente ejecuta las instrucciones de un programa?', 'CPU', ['RAM', 'Disco duro', 'Fuente de poder'],
      'Unidad central de...', 'La CPU busca, decodifica y ejecuta instrucciones.'),
    S('Cuantos bits tiene un byte?', '8', ['4', '16', '32'], 'Dos nibbles.', 'Un byte son 8 bits.'),
    O('Ordena el ciclo de instruccion.', ['Buscar (fetch)', 'Decodificar', 'Ejecutar'], 'Primero traerla de memoria.',
      'Fetch, decode y execute.'),
    T('Escribe el numero 5 en binario.', '101', '4 + 1.', '5 = 1*4 + 0*2 + 1*1.', ['0101', '00000101']),
    T('Escribe la sigla de la memoria volatil de acceso aleatorio.', 'RAM', 'Random Access Memory.',
      'La RAM pierde su contenido al apagar el equipo.'),
], [
    S('Que arquitectura usa la misma memoria para datos e instrucciones?', 'Von Neumann', ['Harvard', 'RISC', 'Pipeline'],
      'La mas comun.', 'Von Neumann comparte memoria y bus para datos e instrucciones.'),
    S('Que registro guarda la direccion de la siguiente instruccion?', 'Contador de programa (PC)',
      ['Acumulador', 'Registro de estado', 'Puntero de pila'], 'Program Counter.', 'El PC apunta a la proxima instruccion.'),
    O('Ordena las memorias de MAS rapida a MAS lenta.', ['Registros', 'Cache', 'RAM', 'Disco'],
      'Lo mas cercano a la CPU es lo mas rapido.', 'Jerarquia de memoria: registros, cache, RAM y almacenamiento.'),
    T('Escribe el numero binario 1101 en decimal.', '13', '8 + 4 + 1.', '1101 = 8 + 4 + 0 + 1 = 13.'),
    T('Escribe el numero decimal 255 en hexadecimal.', 'FF', '15 * 16 + 15.', '255 = FF en hexadecimal.', ['0xff']),
], [
    S('Que tecnica ejecuta etapas de distintas instrucciones al mismo tiempo?', 'Segmentacion (pipeline)',
      ['Interrupcion', 'Paginacion', 'DMA'], 'Linea de montaje.', 'El pipeline solapa busqueda, decodificacion y ejecucion.'),
    S('Que caracteriza a una arquitectura RISC?', 'Pocas instrucciones simples de tamano fijo',
      ['Muchas instrucciones complejas', 'No tiene registros', 'No tiene cache'], 'Reduced.', 'RISC usa un conjunto reducido de instrucciones simples.'),
    O('Ordena la atencion de una interrupcion.',
      ['El dispositivo envia la senal', 'La CPU guarda su estado', 'Se ejecuta la rutina de servicio', 'Se restaura el estado y se continua'],
      'Guardar antes de atender.', 'Senal, guardar contexto, atender y restaurar.'),
    T('Cuantos valores distintos se pueden representar con 10 bits?', '1024', '2 elevado a 10.', '2^10 = 1024.'),
    T('Escribe el complemento a dos, en 8 bits, de -1.', '11111111', 'Invierte 00000001 y suma 1.', '00000001 -> 11111110 + 1 = 11111111.'),
], [
    S('Cache: 1 ns, 10 % de fallos, la RAM agrega 50 ns por fallo. Tiempo medio de acceso?', '6 ns', ['50 ns', '1 ns', '25 ns'],
      'Acierto + tasa de fallos x penalizacion.', '1 + 0.1 * 50 = 6 ns.'),
    S('Que principio explica que una memoria cache funcione?', 'Localidad temporal y espacial',
      ['Ley de Moore', 'Teorema de Nyquist', 'Ley de Ohm'], 'Se reusan datos cercanos.', 'Los programas reusan datos recientes y vecinos.'),
    O('Ordena las etapas del pipeline clasico MIPS.', ['IF (busqueda)', 'ID (decodificacion)', 'EX (ejecucion)', 'MEM y WB (memoria y escritura)'],
      'IF-ID-EX-MEM-WB.', 'El pipeline clasico tiene IF, ID, EX, MEM y WB.'),
    T('Un procesador de 2 GHz ejecuta un programa de 4 000 millones de ciclos. Cuantos segundos tarda?', '2',
      'Ciclos / frecuencia.', '4e9 / 2e9 = 2 s.'),
    T('Escribe el numero hexadecimal 2A en decimal.', '42', '2 * 16 + 10.', '2A = 32 + 10 = 42.'),
])

materia('si', 'Sistemas de informacion', [
    S('Que es un sistema de informacion?', 'Personas, datos, procesos y tecnologia que producen informacion',
      ['Solo un computador', 'Solo una base de datos', 'Un programa de diseno'], 'No es solo tecnologia.',
      'Un SI integra personas, procesos, datos y TI para apoyar las decisiones.'),
    S('Cual es la diferencia entre dato e informacion?', 'La informacion es el dato procesado y con contexto',
      ['Son lo mismo', 'El dato es mas util', 'La informacion es solo numerica'], 'Contexto y significado.',
      'Los datos son hechos aislados; la informacion les da sentido.'),
    O('Ordena el ciclo basico de un sistema de informacion.', ['Entrada', 'Procesamiento', 'Salida', 'Retroalimentacion'],
      'Entrada, proceso, salida y...', 'Entrada, proceso, salida y retroalimentacion.'),
    T('Escribe la sigla del sistema que procesa las transacciones diarias (en ingles).', 'TPS', 'Transaction Processing System.',
      'Los TPS registran ventas, pagos y operaciones rutinarias.'),
    T('Escribe la sigla del sistema que integra todos los procesos de la empresa.', 'ERP', 'Enterprise Resource Planning.',
      'El ERP integra finanzas, inventario, nomina y mas en una sola plataforma.'),
], [
    S('Que tipo de sistema apoya a la alta gerencia con indicadores resumidos?', 'EIS (informacion ejecutiva)',
      ['TPS', 'Hoja de calculo personal', 'Sistema operativo'], 'Ejecutivos.', 'El EIS presenta indicadores clave para decisiones estrategicas.'),
    S('Que sistema gestiona la relacion con los clientes?', 'CRM', ['ERP', 'SCM', 'DSS'], 'Customer...',
      'El CRM centraliza la informacion y la atencion de los clientes.'),
    O('Ordena los sistemas por nivel, de la base a la cima de la organizacion.', ['TPS (operativo)', 'MIS (gestion)', 'DSS (decision)', 'EIS (estrategico)'],
      'Las operaciones van abajo.', 'TPS, MIS, DSS y EIS sirven a niveles cada vez mas altos.'),
    T('Escribe la sigla del sistema que gestiona la cadena de suministro (en ingles).', 'SCM', 'Supply Chain...',
      'El SCM coordina proveedores, produccion y distribucion.'),
    T('Escribe la sigla de los sistemas de apoyo a la decision (en ingles).', 'DSS', 'Decision Support System.',
      'El DSS usa modelos y datos para analizar alternativas.'),
], [
    S('Que atributo de la informacion indica que llega a tiempo para decidir?', 'Oportunidad', ['Exactitud', 'Completitud', 'Relevancia'],
      'A tiempo.', 'Informacion correcta pero tardia no sirve para decidir.'),
    S('Segun Porter, que estrategia busca un sistema que reduce los costos operativos?', 'Liderazgo en costos',
      ['Diferenciacion', 'Enfoque', 'Integracion vertical'], 'Michael Porter.', 'Las estrategias genericas: costos, diferenciacion o enfoque.'),
    O('Ordena el ciclo de vida clasico de desarrollo de un SI.', ['Investigacion preliminar', 'Analisis de requerimientos', 'Diseno', 'Implementacion y mantenimiento'],
      'Primero entender el problema.', 'Investigar, analizar, disenar e implementar.'),
    T('Que modelo de Porter divide la empresa en actividades primarias y de apoyo? (cadena de ...)', 'valor', 'Cadena de ...',
      'La cadena de valor muestra donde se crea valor.', ['cadena de valor']),
    T('Escribe la sigla de inteligencia de negocios (en ingles).', 'BI', 'Business Intelligence.',
      'BI transforma datos en informacion para decidir.'),
], [
    S('Cual es una de las cinco fuerzas de Porter?', 'Amenaza de productos sustitutos',
      ['Tasa de cambio', 'Numero de empleados', 'Tamano de la oficina'], 'Son 5.', 'Rivalidad, entrantes, sustitutos, proveedores y clientes.'),
    S('Que es un almacen de datos (data warehouse)?', 'Un repositorio integrado e historico para analisis',
      ['Una base transaccional', 'Un disco externo', 'Una hoja de calculo'], 'OLAP, no OLTP.', 'El data warehouse integra datos historicos para BI.'),
    O('Ordena el proceso ETL.', ['Extraer datos de las fuentes', 'Transformar y limpiar', 'Cargar en el almacen'],
      'E-T-L.', 'Extraer, transformar y cargar.'),
    T('Escribe la sigla del procesamiento analitico en linea (cubos).', 'OLAP', 'Online Analytical Processing.',
      'OLAP permite analizar datos por dimensiones.'),
    T('Cuantas fuerzas competitivas propone Porter?', '5', 'Cinco...', 'Rivalidad, nuevos entrantes, sustitutos, proveedores y clientes.', ['cinco']),
])

materia('psi', 'Planeacion de sistemas de informacion', [
    S('Cual es el objetivo de la planeacion de sistemas de informacion?', 'Alinear los sistemas con la estrategia de la empresa',
      ['Comprar el hardware mas caro', 'Programar sin documentacion', 'Reducir el personal de TI'], 'Estrategia.',
      'El plan de SI alinea las inversiones de TI con los objetivos del negocio.'),
    S('Que documento recoge la vision, los objetivos y los proyectos de TI de una organizacion?', 'Plan estrategico de TI',
      ['Manual de usuario', 'Factura', 'Acta de entrega'], 'PETI.', 'El plan estrategico de TI orienta proyectos e inversiones.'),
    O('Ordena la elaboracion de un plan de sistemas.',
      ['Entender la estrategia del negocio', 'Diagnosticar la situacion actual de TI', 'Definir la situacion deseada', 'Priorizar proyectos'],
      'Primero el negocio.', 'Estrategia, diagnostico, situacion deseada y portafolio priorizado.'),
    T('Escribe la sigla del Plan Estrategico de Tecnologias de la Informacion.', 'PETI', 'P-E-T-I.', 'El PETI alinea la TI con la estrategia.'),
    T('Como se llama el analisis de la situacion actual antes de planear?', 'diagnostico', 'Diag...',
      'El diagnostico describe la situacion actual de TI.', ['el diagnostico', 'as is', 'as-is']),
], [
    S('Que metodologia de IBM planea los sistemas a partir de los procesos del negocio?', 'BSP (Business Systems Planning)',
      ['Scrum', 'ITIL', 'PMBOK'], 'Planeacion de sistemas de negocio.', 'BSP deriva la arquitectura de datos de los procesos de la empresa.'),
    S('Que tecnica cruza procesos y datos para ver quien crea o usa cada dato?', 'Matriz CRUD',
      ['Diagrama de Gantt', 'Diagrama de Ishikawa', 'Histograma'], 'Crear, leer, actualizar, borrar.',
      'La matriz CRUD muestra que proceso crea, lee, actualiza o borra cada dato.'),
    O('Ordena la priorizacion de un portafolio de proyectos de TI.',
      ['Listar los proyectos candidatos', 'Evaluar beneficio y costo', 'Evaluar riesgo y alineacion', 'Ordenar y asignar presupuesto'],
      'Evaluar antes de ordenar.', 'Candidatos, beneficio y costo, riesgo y priorizacion.'),
    T('En la matriz CRUD, que letra significa leer?', 'R', 'Read.', 'CRUD: Create, Read, Update, Delete.'),
    T('Completa: factores criticos de ____.', 'exito', 'FCE.', 'Los factores criticos de exito guian que sistemas priorizar.',
      ['factores criticos de exito']),
], [
    S('Que matriz clasifica las aplicaciones como estrategicas, de alto potencial, clave o de soporte?', 'Matriz de McFarlan',
      ['Matriz BCG', 'Matriz RACI', 'Matriz de Eisenhower'], 'Cartera de aplicaciones.',
      'McFarlan clasifica el portafolio segun su impacto actual y futuro.'),
    S('Que indicador mide si un proyecto de TI recupera su inversion?', 'Retorno de la inversion (ROI)',
      ['Lineas de codigo', 'Cantidad de reuniones', 'Velocidad del procesador'], 'Retorno...', 'El ROI compara el beneficio neto con la inversion.'),
    O('Ordena el analisis de brechas en la planeacion de TI.',
      ['Describir el estado actual', 'Describir el estado deseado', 'Identificar las brechas', 'Definir proyectos para cerrarlas'],
      'El actual antes que el deseado.', 'Actual, deseado, brechas y proyectos.'),
    T('Una inversion de 100 genera un beneficio neto de 30. Cual es el ROI en porcentaje?', '30', 'Beneficio / inversion.',
      '30 / 100 = 30 %.', ['30%', '30 %']),
    T('Escribe la sigla en ingles del cuadro de mando integral de Kaplan y Norton.', 'BSC', 'Balanced Scorecard.',
      'El BSC mide finanzas, clientes, procesos y aprendizaje.'),
], [
    S('Que perspectiva NO pertenece al Balanced Scorecard?', 'Perspectiva de hardware',
      ['Financiera', 'Clientes', 'Aprendizaje y crecimiento'], 'Son cuatro.', 'Financiera, clientes, procesos internos y aprendizaje y crecimiento.'),
    S('En la matriz de McFarlan, un sistema critico hoy pero sin impacto futuro es:', 'Clave (operativo critico)',
      ['Estrategico', 'De alto potencial', 'De soporte'], 'Importa hoy.', 'Clave: critico en el presente, poco relevante en el futuro.'),
    O('Ordena el ciclo de gobierno de un plan de TI.', ['Aprobar el plan con la direccion', 'Ejecutar los proyectos', 'Medir con indicadores', 'Ajustar el plan'],
      'Planear, hacer, verificar, actuar.', 'Aprobar, ejecutar, medir y ajustar.'),
    T('Cuantas perspectivas tiene el Balanced Scorecard?', '4', 'Kaplan y Norton.', 'Financiera, clientes, procesos internos y aprendizaje.', ['cuatro']),
    T('Escribe la sigla en ingles del ciclo Planear-Hacer-Verificar-Actuar.', 'PDCA', 'Deming.', 'PDCA: Plan, Do, Check, Act.', ['phva']),
])

materia('finanzas', 'Administracion financiera', [
    S('Que estado financiero muestra activos, pasivos y patrimonio?', 'Balance general',
      ['Estado de resultados', 'Flujo de caja', 'Presupuesto'], 'Una foto en una fecha.', 'El balance general muestra la situacion financiera en una fecha.'),
    S('Cual es la ecuacion contable basica?', 'Activo = Pasivo + Patrimonio',
      ['Activo = Ingresos - Gastos', 'Pasivo = Activo + Patrimonio', 'Utilidad = Activo - Pasivo'],
      'Lo que tienes = lo que debes + lo que es tuyo.', 'Todo activo se financia con deuda (pasivo) o con recursos propios.'),
    O('Ordena el estado de resultados basico.', ['Ingresos', '- Costos y gastos', '= Utilidad antes de impuestos', '- Impuestos = Utilidad neta'],
      'Arriba los ingresos.', 'Ingresos menos costos, utilidad antes de impuestos y utilidad neta.'),
    T('Activos = 500 y pasivos = 300. Cuanto es el patrimonio?', '200', 'Despeja la ecuacion contable.', '500 - 300 = 200.'),
    T('Ingresos = 1000 y gastos = 750. Cual es la utilidad?', '250', 'Resta.', '1000 - 750 = 250.'),
], [
    S('Que mide la razon corriente (activo corriente / pasivo corriente)?', 'La liquidez a corto plazo',
      ['La rentabilidad', 'El endeudamiento a largo plazo', 'La productividad'], 'Pagar deudas cercanas.',
      'Indica cuantos pesos de activo corriente hay por cada peso de deuda corriente.'),
    S('Que es el interes compuesto?', 'Interes calculado tambien sobre los intereses acumulados',
      ['Interes fijo sobre el capital inicial', 'Un descuento por pronto pago', 'Un impuesto'], 'Interes sobre interes.',
      'Con interes compuesto los intereses se capitalizan.'),
    O('Ordena la elaboracion de un presupuesto.', ['Estimar ventas', 'Estimar costos y gastos', 'Proyectar el flujo de caja', 'Comparar con lo real y ajustar'],
      'Primero las ventas.', 'Ventas, costos, flujo de caja y control.'),
    T('Activo corriente = 300 y pasivo corriente = 150. Cual es la razon corriente?', '2', 'Divide.', '300 / 150 = 2.', ['2.0']),
    T('1000 al 10 % de interes simple por periodo, durante 2 periodos. Cuanto interes se gana?', '200', 'Capital x tasa x tiempo.',
      '1000 * 0.10 * 2 = 200.'),
], [
    S('Que mide el margen neto?', 'La utilidad neta sobre las ventas', ['Activos sobre pasivos', 'Deuda sobre patrimonio', 'Ventas sobre activos'],
      'Rentabilidad de las ventas.', 'Margen neto = utilidad neta / ventas.'),
    S('Que es el punto de equilibrio?', 'El nivel de ventas en que la utilidad es cero',
      ['El maximo de ventas', 'La deuda total', 'El precio de la accion'], 'Ni gana ni pierde.', 'En el punto de equilibrio los ingresos cubren los costos.'),
    O('Ordena el calculo del punto de equilibrio en unidades.',
      ['Identificar los costos fijos', 'Calcular el margen de contribucion', 'Dividir los costos fijos entre el margen', 'Interpretar las unidades minimas'],
      'Margen = precio - costo variable.', 'PE = costos fijos / (precio - costo variable).'),
    T('Costos fijos = 1000, precio = 15 y costo variable = 5. Punto de equilibrio en unidades?', '100', 'CF / (P - CV).', '1000 / 10 = 100 unidades.'),
    T('1000 al 10 % compuesto durante 2 periodos. Cual es el valor final?', '1210', '1000 * 1.1 * 1.1.', '1000 * 1.21 = 1210.', ['1210.00']),
], [
    S('Que es el WACC?', 'El costo promedio ponderado del capital', ['La tasa de inflacion', 'El valor de las acciones', 'La utilidad por accion'],
      'Deuda y patrimonio ponderados.', 'El WACC pondera el costo de la deuda y el del patrimonio.'),
    S('Un mayor endeudamiento aumenta principalmente:', 'El riesgo financiero', ['La liquidez', 'Las ventas', 'El activo fijo'],
      'Mas compromisos fijos.', 'Mas deuda implica pagos fijos de intereses y mas riesgo.'),
    O('Ordena el analisis Du Pont de la rentabilidad del patrimonio (ROE).', ['Margen neto', 'x Rotacion de activos', 'x Apalancamiento', '= ROE'],
      'Margen por rotacion por apalancamiento.', 'ROE = margen neto * rotacion de activos * multiplicador de capital.'),
    T('Valor presente de 1100 recibidos en 1 periodo, con tasa del 10 %?', '1000', '1100 / 1.1.', 'VP = 1100 / 1.10 = 1000.'),
    T('Utilidad neta = 50 y patrimonio = 250. Cual es el ROE en porcentaje?', '20', 'Utilidad / patrimonio.', '50 / 250 = 20 %.', ['20%', '20 %']),
])

materia('ingsoft2', 'Ingenieria de software II', [
    S('Que tipo de mantenimiento corrige errores encontrados en produccion?', 'Correctivo', ['Perfectivo', 'Adaptativo', 'Preventivo'],
      'Corregir.', 'El correctivo arregla defectos; el adaptativo ajusta el sistema a cambios del entorno.'),
    S('Que es una prueba de regresion?', 'Volver a probar lo que ya funcionaba despues de un cambio',
      ['Probar por primera vez', 'Medir la velocidad', 'Borrar pruebas viejas'], 'No romper lo anterior.',
      'La regresion detecta efectos colaterales de un cambio.'),
    O('Ordena los niveles de prueba de menor a mayor alcance.', ['Unitarias', 'Integracion', 'Sistema', 'Aceptacion'],
      'De la pieza al todo.', 'Unidad, integracion, sistema y aceptacion del cliente.'),
    T('Como se llama mejorar la estructura interna del codigo sin cambiar lo que hace? (en ingles)', 'refactoring', 'Re...',
      'Refactorizar mejora el diseno sin alterar el comportamiento.', ['refactorizacion', 'refactorizar']),
    T('Escribe la sigla en ingles de entrega o despliegue continuo.', 'CD', 'Continuous Delivery.',
      'CD automatiza la entrega del software listo para produccion.'),
], [
    S('Que arquitectura separa Modelo, Vista y Controlador?', 'MVC', ['P2P', 'SOA', 'ETL'], 'M-V-C.',
      'MVC separa los datos, la presentacion y la logica de control.'),
    S('Que tipo de prueba se hace sin conocer el codigo interno?', 'Caja negra', ['Caja blanca', 'Cobertura de ramas', 'Analisis estatico'],
      'Solo entradas y salidas.', 'En caja negra se prueba el comportamiento segun la especificacion.'),
    O('Ordena el ciclo de gestion de un defecto.', ['Reportar el defecto', 'Reproducir y priorizar', 'Corregir', 'Verificar y cerrar'],
      'Primero se reporta.', 'Reporte, priorizacion, correccion y verificacion.'),
    T('Como se llama el patron que define una familia de algoritmos intercambiables? (en ingles)', 'strategy', 'Estrategia.',
      'Strategy encapsula algoritmos intercambiables detras de una interfaz.', ['estrategia']),
    T('Como se llama el porcentaje de codigo que ejecutan las pruebas? (en ingles)', 'coverage', 'Cobertura.',
      'La cobertura indica cuanto codigo ejecutan las pruebas.', ['cobertura', 'cobertura de codigo', 'code coverage']),
], [
    S('Que metrica mide el grado en que los modulos dependen unos de otros?', 'Acoplamiento',
      ['Cohesion', 'Complejidad ciclomatica', 'Lineas de codigo'], 'Se busca bajo.', 'Bajo acoplamiento y alta cohesion facilitan el mantenimiento.'),
    S('Que patron agrega responsabilidades a un objeto envolviendolo?', 'Decorator', ['Singleton', 'Facade', 'Prototype'],
      'Envoltorio.', 'Decorator envuelve un objeto para agregarle comportamiento sin cambiar su clase.'),
    O('Ordena una prueba unitaria con el patron AAA.', ['Arrange: preparar los datos', 'Act: ejecutar el metodo', 'Assert: comprobar el resultado'],
      'Preparar, actuar, afirmar.', 'AAA: Arrange, Act, Assert.'),
    T('Que patron ofrece una interfaz simple a un subsistema complejo? (en ingles)', 'facade', 'Fachada.',
      'Facade simplifica el acceso a un conjunto de clases.', ['fachada']),
    T('Como se llama el objeto falso que simula una dependencia en una prueba? (en ingles)', 'mock', 'Simulacro.',
      'Un mock reemplaza una dependencia y verifica las llamadas.', ['mock object', 'mocks']),
], [
    S('Que norma ISO define el modelo de calidad del producto de software?', 'ISO/IEC 25010', ['ISO 9001', 'ISO 27001', 'ISO 14001'],
      'SQuaRE.', 'ISO/IEC 25010 define caracteristicas como fiabilidad, usabilidad y mantenibilidad.'),
    S('En CMMI, que nivel corresponde a procesos definidos en toda la organizacion?', 'Nivel 3', ['Nivel 1', 'Nivel 2', 'Nivel 5'],
      'Inicial, gestionado, definido...', 'CMMI: 1 inicial, 2 gestionado, 3 definido, 4 cuantitativo, 5 en optimizacion.'),
    O('Ordena un pipeline de integracion continua.', ['Push al repositorio', 'Compilacion automatica', 'Pruebas automaticas', 'Reporte y artefacto'],
      'Todo empieza con el commit.', 'Push, compilacion, pruebas y reporte.'),
    T('Cuantos niveles de madurez tiene CMMI?', '5', 'De 1 a ...', 'Inicial, gestionado, definido, cuantitativo y en optimizacion.', ['cinco']),
    T('Que patron guarda el estado de un objeto para poder deshacer? (en ingles)', 'memento', 'Recuerdo.',
      'Memento captura y restaura el estado sin romper el encapsulamiento.'),
])

materia('sic', 'Sistemas inteligentes computacionales', [
    _q('mineria', 0, 0),
    S('Que es un agente inteligente?', 'Un sistema que percibe su entorno y actua para lograr objetivos',
      ['Un virus informatico', 'Una base de datos', 'Un cable de red'], 'Percibe y actua.', 'Un agente percibe con sensores y actua con actuadores.'),
    O('Ordena el ciclo de un agente inteligente.', ['Percibir el entorno', 'Razonar y decidir', 'Actuar'], 'Los sensores primero.',
      'Percepcion, decision y accion.'),
    T('Escribe la sigla en ingles de inteligencia artificial.', 'AI', 'Artificial Intelligence.', 'IA en espanol, AI en ingles.', ['ia']),
    T('Como se llama la prueba que propuso Alan Turing para saber si una maquina piensa? (test de ...)', 'Turing', 'Alan ...',
      'En el test de Turing un juez conversa sin saber si habla con una persona o una maquina.', ['test de turing', 'turing test']),
], [
    _q('mineria', 1, 1),
    S('Que busqueda explora primero todos los nodos de un mismo nivel?', 'Busqueda en anchura (BFS)',
      ['Busqueda en profundidad (DFS)', 'A*', 'Busqueda voraz'], 'Por niveles.', 'BFS usa una cola y explora nivel por nivel.'),
    _q('mineria', 1, 2),
    _q('mineria', 2, 3),
    T('Como se llama la unidad basica de una red neuronal artificial?', 'neurona', 'Inspirada en el cerebro.',
      'Cada neurona suma entradas ponderadas y aplica una funcion de activacion.', ['perceptron', 'la neurona']),
], [
    _q('mineria', 2, 0),
    S('Que algoritmo de busqueda usa f(n) = g(n) + h(n)?', 'A*', ['BFS', 'DFS', 'Minimax'], 'Costo + heuristica.',
      'A* combina el costo recorrido con una heuristica admisible.'),
    O('Ordena un algoritmo genetico.', ['Crear una poblacion inicial', 'Evaluar la aptitud', 'Seleccionar y cruzar', 'Mutar y repetir'],
      'Primero la poblacion.', 'Poblacion, evaluacion, seleccion y cruce, y mutacion en cada generacion.'),
    T('Perceptron con pesos 0.5 y 0.5, entradas 1 y 1, y umbral 0.8. Se activa? (si / no)', 'si', 'Suma ponderada y compara con el umbral.',
      '0.5 + 0.5 = 1, mayor que 0.8: se activa.', ['1', 'verdadero', 'true']),
    T('Como se llama el algoritmo que ajusta los pesos propagando el error hacia atras? (en ingles)', 'backpropagation', 'back...',
      'Backpropagation calcula los gradientes capa por capa.', ['retropropagacion']),
], [
    _q('mineria', 3, 0),
    S('Que logica permite grados de verdad entre 0 y 1?', 'Logica difusa', ['Logica booleana', 'Logica de predicados', 'Algebra relacional'],
      'Fuzzy.', 'La logica difusa maneja la pertenencia parcial a un conjunto.'),
    O('Ordena el entrenamiento de una red neuronal en una epoca.',
      ['Propagar las entradas hacia adelante', 'Calcular el error', 'Retropropagar el error', 'Actualizar los pesos'],
      'Adelante, error, atras.', 'Propagacion, perdida, retropropagacion y actualizacion de pesos.'),
    _q('mineria', 3, 3),
    T('En minimax, que jugador busca el valor mas alto?', 'max', 'Su nombre lo dice.', 'MAX maximiza la evaluacion; MIN la minimiza.',
      ['maximizador', 'jugador max']),
])

materia('mgti', 'Modelos de gestion de tecnologias de la informacion', [
    S('Que marco reune buenas practicas para la gestion de servicios de TI?', 'ITIL', ['UML', 'SQL', 'HTML'],
      'Biblioteca de infraestructura de TI.', 'ITIL describe como disenar, operar y mejorar los servicios de TI.'),
    S('Que es un incidente en ITIL?', 'Una interrupcion no planificada de un servicio', ['Un cambio planeado', 'Una compra de equipos', 'Un contrato'],
      'Algo dejo de funcionar.', 'Un incidente afecta un servicio; se busca restablecerlo lo antes posible.'),
    O('Ordena la atencion de un incidente.', ['Registrar', 'Clasificar y priorizar', 'Diagnosticar y resolver', 'Cerrar'],
      'Todo empieza en el registro.', 'Registro, clasificacion, resolucion y cierre.'),
    T('Escribe la sigla en ingles del acuerdo de nivel de servicio.', 'SLA', 'Service Level Agreement.',
      'El SLA fija lo que el proveedor se compromete a entregar.', ['ans']),
    T('Como se llama el punto unico de contacto entre los usuarios y TI? (en ingles, dos palabras)', 'service desk', 'Mesa de servicio.',
      'El service desk recibe y gestiona solicitudes e incidentes.', ['mesa de servicio', 'mesa de ayuda', 'help desk']),
], [
    S('Que diferencia a un problema de un incidente en ITIL?', 'El problema es la causa raiz de uno o mas incidentes',
      ['Son lo mismo', 'El problema se resuelve mas rapido', 'El incidente es la causa'], 'Causa contra sintoma.',
      'La gestion de problemas busca la causa raiz para evitar que se repita.'),
    S('Que proceso controla las modificaciones a la infraestructura de TI?', 'Gestion de cambios',
      ['Gestion de incidentes', 'Gestion financiera', 'Mesa de servicio'], 'Cambios planeados.',
      'La gestion de cambios evalua y autoriza modificaciones con bajo riesgo.'),
    O('Ordena las fases del ciclo de vida del servicio de ITIL v3.', ['Estrategia', 'Diseno', 'Transicion', 'Operacion'],
      'La mejora continua acompana a todas.', 'Estrategia, diseno, transicion y operacion, con mejora continua.'),
    T('Escribe la sigla de la base de datos de la gestion de configuracion.', 'CMDB', 'Configuration Management DataBase.',
      'La CMDB registra los elementos de configuracion y sus relaciones.'),
    T('Completa la norma de gestion de servicios de TI: ISO/IEC ____.', '20000', 'Veinte mil.',
      'ISO/IEC 20000 certifica la gestion de servicios de TI.', ['iso 20000', 'iso/iec 20000']),
], [
    S('Que marco separa el gobierno de TI de la gestion de TI?', 'COBIT', ['ITIL v2', 'Scrum', 'Six Sigma'], 'De ISACA.',
      'COBIT distingue el gobierno (evaluar, dirigir, monitorear) de la gestion.'),
    S('Que norma ISO trata el gobierno corporativo de TI?', 'ISO/IEC 38500', ['ISO 9001', 'ISO 27002', 'ISO 22301'], 'Gobierno.',
      'ISO/IEC 38500 da principios para que la direccion gobierne la TI.'),
    O('Ordena las actividades de gobierno de COBIT (EDM).', ['Evaluar', 'Dirigir', 'Monitorear'], 'E-D-M.',
      'El gobierno evalua, dirige y monitorea.'),
    T('Un servicio debia estar 720 horas disponible y estuvo caido 7.2. Cual fue su disponibilidad? (porcentaje)', '99',
      '(720 - 7.2) / 720.', '712.8 / 720 = 0.99 = 99 %.', ['99%', '99 %']),
    T('Escribe la sigla en ingles del tiempo medio entre fallos.', 'MTBF', 'Mean Time Between Failures.', 'El MTBF mide la confiabilidad.'),
], [
    S('Que es un error conocido en ITIL?', 'Un problema con causa identificada y solucion temporal',
      ['Un incidente sin registrar', 'Un cambio de emergencia', 'Un fallo de hardware nuevo'], 'Known error.',
      'El error conocido documenta la causa y un workaround hasta la solucion definitiva.'),
    S('En ITIL 4, que integra principios, gobierno, cadena de valor, practicas y mejora?', 'El sistema de valor del servicio (SVS)',
      ['La matriz RACI', 'El diagrama de Gantt', 'La cadena de suministro'], 'Service Value System.',
      'El SVS describe como los componentes trabajan juntos para crear valor.'),
    O('Ordena la gestion de un cambio normal.', ['Registrar la solicitud (RFC)', 'Evaluar el riesgo', 'Aprobar en el CAB', 'Implementar y revisar'],
      'El CAB aprueba.', 'RFC, evaluacion, aprobacion y revision posterior.'),
    T('Escribe la sigla del comite que asesora la aprobacion de cambios.', 'CAB', 'Change Advisory Board.', 'El CAB evalua los cambios importantes.'),
    T('MTBF = 990 horas y MTTR = 10 horas. Cual es la disponibilidad? (porcentaje)', '99', 'MTBF / (MTBF + MTTR).',
      '990 / 1000 = 99 %.', ['99%', '99 %']),
])

materia('fepi', 'Formulacion y evaluacion de proyectos informaticos', [
    S('Que estudio analiza si existe demanda para el producto del proyecto?', 'Estudio de mercado',
      ['Estudio tecnico', 'Estudio legal', 'Estudio ambiental'], 'Clientes y competencia.', 'El estudio de mercado estima demanda, oferta y precios.'),
    S('Que es el flujo de caja de un proyecto?', 'Las entradas y salidas de dinero en cada periodo',
      ['El balance general', 'La lista de tareas', 'El organigrama'], 'Entradas y salidas.', 'El flujo de caja registra ingresos y egresos por periodo.'),
    O('Ordena las etapas de formulacion de un proyecto.', ['Identificar la idea', 'Estudio de mercado', 'Estudio tecnico', 'Evaluacion financiera'],
      'La idea primero.', 'Idea, mercado, estudio tecnico y evaluacion financiera.'),
    T('Una inversion de 1000 genera 250 por periodo. En cuantos periodos se recupera?', '4', 'Inversion / flujo.', '1000 / 250 = 4 periodos.'),
    T('Escribe la sigla del valor presente neto.', 'VPN', 'Valor ...', 'El VPN suma los flujos descontados menos la inversion.', ['van']),
], [
    S('Si el VPN de un proyecto es positivo, el proyecto:', 'Conviene: rinde mas que la tasa exigida',
      ['Pierde dinero', 'Es indiferente', 'No se puede evaluar'], 'Mayor que cero.', 'VPN > 0: el proyecto supera la tasa de descuento.'),
    S('Que es la TIR?', 'La tasa que hace el VPN igual a cero', ['La tasa de inflacion', 'El impuesto de renta', 'La tasa del banco'],
      'Interna.', 'La TIR iguala el valor presente de los flujos con la inversion.'),
    O('Ordena el calculo del VPN.', ['Estimar los flujos de caja', 'Elegir la tasa de descuento', 'Descontar cada flujo', 'Restar la inversion inicial'],
      'Primero los flujos.', 'Flujos, tasa, descuento y resta de la inversion.'),
    T('Valor presente de 121 recibidos en 2 periodos al 10 %?', '100', '121 / 1.1^2.', '121 / 1.21 = 100.'),
    T('Escribe la sigla de la tasa interna de retorno.', 'TIR', 'Tasa interna...', 'La TIR es la rentabilidad propia del proyecto.', ['irr']),
], [
    S('Si la TIR de un proyecto es menor que la tasa de oportunidad, conviene:', 'Rechazarlo', ['Aceptarlo', 'Duplicar la inversion', 'No importa'],
      'Compara con lo que exiges.', 'Si la TIR es menor que la tasa de oportunidad, el VPN es negativo.'),
    S('Que analisis cambia una variable a la vez para ver su efecto en el VPN?', 'Analisis de sensibilidad',
      ['Analisis DOFA', 'Diagrama de Gantt', 'Analisis de Pareto'], 'Que pasa si...', 'La sensibilidad mide que tan robusto es el resultado.'),
    O('Ordena un analisis costo-beneficio de un sistema.', ['Identificar los costos', 'Identificar los beneficios', 'Monetizar y descontar', 'Comparar y decidir'],
      'Costos y beneficios primero.', 'Identificar, valorar, descontar y decidir.'),
    T('Inversion de 1000 y flujos de 600 en los periodos 1 y 2, con tasa 0 %. Cual es el VPN?', '200', 'Sin descuento: suma y resta.',
      '600 + 600 - 1000 = 200.'),
    T('Beneficios presentes = 1500 y costos presentes = 1000. Cual es la relacion beneficio/costo?', '1.5', 'Divide.', '1500 / 1000 = 1.5.', ['1,5']),
], [
    S('Que modelo estima el esfuerzo del software a partir de las lineas de codigo?', 'COCOMO', ['PERT', 'TIR', 'ROI'],
      'Constructive Cost Model.', 'COCOMO estima esfuerzo y tiempo segun el tamano en miles de lineas.'),
    S('Que tecnica mide el tamano del software por su funcionalidad, sin depender del lenguaje?', 'Puntos de funcion',
      ['Lineas de codigo', 'Pantallas a ojo', 'Horas de reunion'], 'Function points.',
      'Los puntos de funcion cuentan entradas, salidas, consultas, archivos e interfaces.'),
    O('Ordena la evaluacion de alternativas de un proyecto.', ['Definir las alternativas', 'Estimar los flujos de cada una', 'Calcular VPN y TIR', 'Elegir la de mayor valor'],
      'Las alternativas primero.', 'Alternativas, flujos, indicadores y decision.'),
    T('Inversion de 1000 y flujo de 1100 en el periodo 1. Cual es la TIR? (porcentaje)', '10', '1000 = 1100 / (1 + TIR).',
      'TIR = 1100 / 1000 - 1 = 10 %.', ['10%', '10 %']),
    T('Con tasa del 10 %: inversion de 1000 y flujo de 1210 en el periodo 2. Cual es el VPN?', '0', '1210 / 1.21 - 1000.', '1000 - 1000 = 0.'),
])

materia('tendencias', 'Tendencias en administracion de sistemas informaticos', [
    _q('nube', 0, 0), _q('nube', 0, 1), _q('nube', 0, 2), _q('nube', 0, 3),
    T('Escribe la sigla en ingles de la red de objetos fisicos conectados a internet.', 'IoT', 'Internet of Things.',
      'El IoT conecta sensores y dispositivos a internet.', ['internet de las cosas', 'internet of things']),
], [
    _q('nube', 1, 0),
    S('Que tecnologia registra transacciones en un libro distribuido e inmutable?', 'Blockchain', ['Hoja de calculo', 'FTP', 'DNS'],
      'Cadena de bloques.', 'Blockchain encadena bloques verificados por una red de nodos.'),
    _q('nube', 1, 2), _q('nube', 1, 3),
    T('Escribe la sigla en ingles de la autenticacion de multiples factores.', 'MFA', 'Multi-Factor...',
      'MFA pide algo que sabes, algo que tienes o algo que eres.', ['2fa', 'autenticacion multifactor']),
], [
    _q('nube', 2, 0), _q('nube', 2, 1), _q('nube', 2, 2), _q('nube', 2, 3), _q('nube', 2, 4),
], [
    _q('nube', 3, 0),
    S('Que enfoque de seguridad asume que ninguna conexion es confiable por defecto?', 'Zero Trust',
      ['Perimetro unico', 'Seguridad por oscuridad', 'Red plana'], 'Nunca confies, siempre verifica.',
      'Zero Trust verifica cada acceso, aunque venga de dentro de la red.'),
    _q('nube', 3, 2), _q('nube', 3, 3),
    T('Como se llama procesar los datos cerca de donde se generan, en vez de en la nube central? (... computing)', 'edge',
      'Borde.', 'El edge computing reduce la latencia al procesar cerca del origen.', ['edge computing', 'computacion en el borde']),
])

# ---------------------------------------------------------------------------------------------
# Malla: (semestre, id, nombre oficial). Las del banco original conservan su contenido.
MALLA = [
    (1, 'fundamentos', 'Fundamentos de programacion'),
    (2, 'poo', None), (2, 'tao', None), (2, 'economia', None),
    (3, 'estructuras', 'Estructuras de datos'), (3, 'arqcomp', None), (3, 'si', None),
    (4, 'algoritmos', 'Analisis y diseno de algoritmos'), (4, 'bd', 'Bases de datos I'), (4, 'psi', None),
    (5, 'ingsoft', 'Ingenieria de software I'), (5, 'web', 'Programacion con tecnologias web'), (5, 'finanzas', None),
    (6, 'ingsoft2', None), (6, 'so', 'Sistemas operativos'), (6, 'sic', None),
    (7, 'auditoria', 'Auditoria de sistemas I'), (7, 'redes', 'Fundamentos de redes de datos'),
    (8, 'mgti', None), (8, 'fepi', None), (8, 'tendencias', None),
    (9, 'arquitectura', 'Arquitectura empresarial'), (9, 'proyectos', 'Gerencia de proyectos tecnologicos'),
]
ELECTIVAS = ['videojuegos', 'mineria', 'nube']   # fuera de la malla: no salen en los hackeos
# Las materias nuevas no tienen profesor invitado en la torre, salvo las dos armadas desde el banco original.
PROFESOR_NUEVAS = {'sic': 'Nestor Dario Duque', 'tendencias': 'Cesar Augusto Palacios'}


def construir():
    temas = []
    for sem, id_, nombre in MALLA:
        if id_ in NUEVAS:
            t = dict(NUEVAS[id_])
            t['profesor'] = PROFESOR_NUEVAS.get(id_, '')
        else:
            t = dict(_base[id_])
            t['nombre'] = nombre or t['nombre']
        t['semestre'] = sem
        temas.append(t)
    return temas


TEMAS = construir()
# Materias de las puertas electronicas sin profesor, segun el piso (el semestre elegido filtra despues).
TEMAS_SALA = {
    'rm_p5': ['fundamentos', 'poo', 'ingsoft', 'ingsoft2', 'web', 'algoritmos'],
    'rm_p4': ['redes', 'so', 'arqcomp', 'tendencias', 'mgti'],
    'rm_p3': ['estructuras', 'sic', 'auditoria', 'algoritmos', 'proyectos', 'ingsoft'],   # v1.1: Piso 1, desarrollo de software
    'rm_p2': ['algoritmos', 'estructuras', 'sic'],
}

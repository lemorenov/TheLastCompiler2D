// ========================================
// THE LAST COMPILER 2D
// scr_tlc_prologo — prologo y epilogo (0.85: rediseno con ritmo)
// Un guion con escenas, cortes a negro con la hora, elecciones y lineas condicionales.
// Campos de cada linea: escena, hora, lugar, voz, texto; opcionales:
//   et: etiqueta | ir: etiqueta a la que salta al terminar | corte: true (corte a negro aunque la escena siga)
//   si: condicion ("credencial", "director", "marca:x"; con "!" delante, negada)
//   opciones: [{t: texto, ir: etiqueta, marca: nombre o ""}]
// La casa (scr_tlc_casa) y el lobby (scr_tlc_lobby) son escenas jugables: su dialogo es su bloque del guion.
// ========================================

function tlc_prologo_datos() {
    return [
        // 06:58 — el despertador
        {escena:"alarma",hora:"06:58",lugar:"CASA DE ALAN / DORMITORIO",voz:"Sistema",texto:"El despertador suena dos veces antes de que Alan lo apague. Por la ventana entra una luz gris. A lo lejos, una sirena."},
        {escena:"alarma",hora:"06:59",lugar:"CASA DE ALAN / DORMITORIO",voz:"Radio",texto:"...y en otras noticias, el ministerio de salud pide calma tras los casos de fiebre alta reportados anoche en el centro de la ciudad..."},
        {escena:"alarma",hora:"06:59",lugar:"CASA DE ALAN / DORMITORIO",voz:"Alan",texto:"Cinco minutos mas... No. Hoy no puedo llegar tarde. Arriba, Miller."},
        // 07:00 — la casa (jugable: este bloque se oye al hablar con Sofia)
        {escena:"casa",hora:"07:00",lugar:"CASA DE ALAN",voz:"Sofia",texto:"Buenos dias, dormilon. Te deje cafe... y unas tostadas que no se quemaron. Esta vez."},
        {escena:"casa",hora:"07:01",lugar:"CASA DE ALAN",voz:"Alan",texto:"Milagro. Y yo que venia preparado para defender a la tostadora."},
        {escena:"casa",hora:"07:01",lugar:"CASA DE ALAN",voz:"Sofia",texto:"Viste las noticias? Gente con fiebre en el centro. Mi hermana dice que el hospital esta lleno desde anoche."},
        {escena:"casa",hora:"07:02",lugar:"CASA DE ALAN",voz:"Alan",texto:"Siempre exageran un poco. Pero si puedes, hoy trabaja desde casa. No salgas si no hace falta."},
        {escena:"casa",hora:"07:02",lugar:"CASA DE ALAN",voz:"Sofia",texto:"Y tu? Te vas a quedar a desayunar conmigo, o el Primer Compilador te necesita mas que yo?",
            opciones:[{t:"Cinco minutos contigo",ir:"desayuno_si",marca:"desayuno"},{t:"Llego tarde, lo siento",ir:"desayuno_no",marca:""}]},
        {escena:"casa",hora:"07:03",lugar:"CASA DE ALAN",voz:"Alan",texto:"Cinco minutos. Los mejores del dia.",et:"desayuno_si"},
        {escena:"casa",hora:"07:08",lugar:"CASA DE ALAN",voz:"Sistema",texto:"Se sientan juntos. Sofia le roba la mitad de la tostada. Por un momento, el ruido de la calle desaparece.",ir:"casa_fin"},
        {escena:"casa",hora:"07:03",lugar:"CASA DE ALAN",voz:"Alan",texto:"Lo siento, amor. Esta noche te lo compenso. Cocino yo.",et:"desayuno_no"},
        {escena:"casa",hora:"07:03",lugar:"CASA DE ALAN",voz:"Sofia",texto:"Te tomo la palabra. Y sin computador en la mesa."},
        {escena:"casa",hora:"07:09",lugar:"CASA DE ALAN",voz:"Sofia",texto:"Conduce con cuidado. No me importa a que hora vuelvas... pero vuelve.",et:"casa_fin"},
        {escena:"casa",hora:"07:09",lugar:"CASA DE ALAN",voz:"Alan",texto:"Siempre vuelvo."},
        // 07:18 — el viaje
        {escena:"viaje",hora:"07:18",lugar:"RUMBO A LABGIT",voz:"Radio",texto:"Ultima hora: aumentan los casos de fiebre alta con episodios de desorientacion. Se recomienda evitar las zonas acordonadas del centro."},
        {escena:"viaje",hora:"07:19",lugar:"RUMBO A LABGIT",voz:"Alan",texto:"El centro... justo por donde paso."},
        {escena:"viaje",hora:"07:21",lugar:"RUMBO A LABGIT",voz:"Sistema",texto:"Una ambulancia lo adelanta con la sirena encendida. Despues otra. Los semaforos parpadean en ambar y nadie toca la bocina."},
        {escena:"viaje",hora:"07:24",lugar:"MENSAJE DE SOFIA",voz:"Sofia / mensaje",texto:"Mi hermana no contesta. Seguro esta de turno. Avisame cuando llegues."},
        {escena:"viaje",hora:"07:24",lugar:"RUMBO A LABGIT",voz:"Alan",texto:"(dictando) Llego en diez. Quedate en casa, por favor. Te escribo."},
        {escena:"viaje",hora:"07:26",lugar:"RUMBO A LABGIT",voz:"Sistema",texto:"La radio sigue con las noticias. Alan tamborilea sobre el volante.",
            opciones:[{t:"Dejar las noticias",ir:"radio_noticias",marca:""},{t:"Poner musica",ir:"radio_musica",marca:"musica"}]},
        {escena:"viaje",hora:"07:27",lugar:"RUMBO A LABGIT",voz:"Radio",texto:"...las autoridades piden no acercarse a personas con fiebre y confusion. Repetimos: mantenga la distancia y no las toque.",et:"radio_noticias",ir:"viaje_fin"},
        {escena:"viaje",hora:"07:27",lugar:"RUMBO A LABGIT",voz:"Sistema",texto:"Alan cambia de emisora. Suena una cancion vieja, de las que cantaba con Leo en la universidad. A mitad del estribillo, la senal se corta.",et:"radio_musica"},
        {escena:"viaje",hora:"07:28",lugar:"RUMBO A LABGIT",voz:"Radio",texto:"Interrumpimos la programacion con un mensaje oficial: permanezca en su lugar de trabajo o en su domicilio hasta nuevo aviso."},
        {escena:"viaje",hora:"07:30",lugar:"RUMBO A LABGIT",voz:"Alan",texto:"Solo es un dia raro. Solo eso.",et:"viaje_fin"},
        // 07:35 — la barrera del parqueadero
        {escena:"parqueadero",hora:"07:35",lugar:"LABGIT / PARQUEADERO -1",voz:"Sistema",texto:"Alan baja la rampa. En la garita, el vigilante de la noche sigue despierto, con la radio pegada a la oreja."},
        {escena:"parqueadero",hora:"07:35",lugar:"LABGIT / PARQUEADERO -1",voz:"Don Rafael",texto:"Buenos dias, ingeniero. Noche larga: tres ambulancias en la puerta y una camioneta de direccion que entro sin registrarse."},
        {escena:"parqueadero",hora:"07:36",lugar:"LABGIT / PARQUEADERO -1",voz:"Alan",texto:"Don Rafael, todavia aqui? Su turno terminaba a las seis."},
        {escena:"parqueadero",hora:"07:36",lugar:"LABGIT / PARQUEADERO -1",voz:"Don Rafael",texto:"Veinte anos en este edificio y nunca me habian pedido quedarme 'hasta nuevo aviso'. Plaza diecisiete, como siempre?"},
        {escena:"parqueadero",hora:"07:37",lugar:"LABGIT / PARQUEADERO -1",voz:"Sistema",texto:"Plaza diecisiete. Alan apaga el motor y se queda un momento quieto, con las manos en el volante. Despues sube al lobby."},
        // 07:40 — el lobby (jugable: este bloque se oye al hablar con Leo)
        {escena:"lobby",hora:"07:40",lugar:"LOBBY / PLANTA BAJA",voz:"Leo",texto:"Miller! Llegaste vivo. Eso ya cuenta como productividad. Y me debes un cafe: el sistema se cayo dos veces ayer. Apuesta ganada."},
        {escena:"lobby",hora:"07:41",lugar:"LOBBY / PLANTA BAJA",voz:"Alan",texto:"Una vez. La segunda fue tu codigo. Oiste las noticias?"},
        {escena:"lobby",hora:"07:41",lugar:"LOBBY / PLANTA BAJA",voz:"Leo",texto:"Que si las oi... Mi mama me llamo tres veces. Dice que no salga de aqui ni para almorzar."},
        {escena:"lobby",hora:"07:42",lugar:"LOBBY / PLANTA BAJA",voz:"Sistema",texto:"Se abre el ascensor privado. El director cruza el lobby con dos escoltas, hablando por telefono en voz baja. No mira a nadie."},
        {escena:"lobby",hora:"07:42",lugar:"LOBBY / PLANTA BAJA",voz:"Leo",texto:"Don German con escolta a esta hora. Eso no es buena senal."},
        {escena:"lobby",hora:"07:43",lugar:"LOBBY / PLANTA BAJA",voz:"Leo",texto:"Oye, antes de que subas: me prestas el carro? El mio sigue en el taller y al mediodia tengo que llevarle las medicinas a mi mama."},
        {escena:"lobby",hora:"07:44",lugar:"LOBBY / PLANTA BAJA",voz:"Alan",texto:"Toma las llaves. Nivel menos uno, plaza diecisiete. Si le haces un rayon, me pagas el cafe entero."},
        {escena:"lobby",hora:"07:44",lugar:"LOBBY / PLANTA BAJA",voz:"Leo",texto:"Lo cuido como si fuera mio. Te lo devuelvo antes de que salgas. Gracias, socio."},
        // 08:05 — la manana
        {escena:"trabajo",hora:"08:05",lugar:"OFICINA DE ALAN / PISO 3",voz:"Sistema",texto:"Reportes, consultas y fallos de acceso: el sistema de puertas de LabGit pide un reinicio cada media hora. Alan trabaja con los auriculares puestos."},
        {escena:"simulacro",hora:"11:00",lugar:"PISO 3 / SIMULACRO",voz:"Megafonia",texto:"Atencion: simulacro de evacuacion. El personal de I+D debe dirigirse a la planta dos. El resto, permanezca en sus puestos."},
        {escena:"simulacro",hora:"11:01",lugar:"OFICINA DE ALAN / PISO 3",voz:"Alan",texto:"Un simulacro en mitad de una crisis sanitaria. Brillante."},
        {escena:"visita",hora:"11:24",lugar:"OFICINA DE ALAN / PISO 3",voz:"Leo",texto:"Toma. Cafe de la cafeteria del Piso 1: el simulacro me pillo alla abajo y no nos dejaron subir hasta ahora."},
        {escena:"visita",hora:"11:24",lugar:"OFICINA DE ALAN / PISO 3",voz:"Alan",texto:"Un cafe entero? Tu estas enfermo."},
        {escena:"visita",hora:"11:25",lugar:"OFICINA DE ALAN / PISO 3",voz:"Sistema",texto:"Leo sonrie, pero tose. Una tos seca y larga. Se apoya en el marco de la puerta."},
        {escena:"visita",hora:"11:25",lugar:"OFICINA DE ALAN / PISO 3",voz:"Leo",texto:"Abrieron no se que ventilacion durante el simulacro. Olia a hospital... Me duele la cabeza desde entonces."},
        {escena:"visita",hora:"11:26",lugar:"OFICINA DE ALAN / PISO 3",voz:"Alan",texto:"Ve a la enfermeria. En serio, Leo."},
        {escena:"visita",hora:"11:26",lugar:"OFICINA DE ALAN / PISO 3",voz:"Leo",texto:"Despues de llevarle las medicinas a mi mama. Prometido."},
        // 13:10 — mensajes
        {escena:"movil",hora:"13:10",lugar:"MENSAJES",voz:"Sofia / mensaje",texto:"Mi hermana me escribio: los pacientes de anoche ya no reconocian a nadie. Ten cuidado, por favor."},
        {escena:"movil",hora:"13:14",lugar:"MENSAJES",voz:"Leo / mensaje",texto:"No voy a almorzar. Me recuesto un rato en la sala de descanso del Piso 1. No le digas a nadie que me robe tu siesta."},
        {escena:"movil",hora:"13:15",lugar:"MENSAJES",voz:"Alan",texto:"(escribiendo) Avisame si necesitas algo. En la tarde te llevo a casa."},
        {escena:"movil",hora:"13:15",lugar:"MENSAJES",voz:"Sistema",texto:"El mensaje queda en 'enviado'. Nunca cambia a 'leido'."},
        // 15:00 — el brote
        {escena:"trabajo",hora:"15:00",lugar:"OFICINA DE ALAN / PISO 3",voz:"Leo / llamada",texto:"Alan... No bajes. Hay gente encerrada en los banos del Piso 3 y seguridad no responde. No me siento bien. Tengo tus llaves... voy por el carro.",corte:true},
        {escena:"trabajo",hora:"15:01",lugar:"OFICINA DE ALAN / PISO 3",voz:"Alan",texto:"Leo, no conduzcas asi. Quedate donde estas. Voy a buscarte."},
        {escena:"trabajo",hora:"15:01",lugar:"OFICINA DE ALAN / PISO 3",voz:"Leo / llamada",texto:"No... no te acerques. Te lo..."},
        {escena:"brote",hora:"15:02",lugar:"OFICINA DE ALAN / PISO 3",voz:"Sistema",texto:"La llamada se corta. En el pasillo, algo golpea una puerta. Una vez. Otra. Despues, un grito."},
        {escena:"brote",hora:"15:04",lugar:"PROTOCOLO DE CONTENCION",voz:"Megafonia",texto:"Atencion. Protocolo de contencion activado. Se restringe la circulacion entre plantas. Permanezcan en sus puestos."},
        {escena:"brote",hora:"15:05",lugar:"OFICINA DE ALAN / PISO 3",voz:"Sistema",texto:"El cierre electronico de la oficina se activa con un chasquido. La luz del pasillo se vuelve roja."},
        {escena:"brote",hora:"15:08",lugar:"MENSAJE DE SOFIA",voz:"Sofia / mensaje",texto:"Estoy en casa. No logro llamarte. Dime que estas bien, por favor."},
        {escena:"brote",hora:"15:09",lugar:"OFICINA DE ALAN / PISO 3",voz:"Alan",texto:"Voy a volver contigo. Primero tengo que abrir esta puerta... y encontrar a Leo."}
    ];
}
function tlc_epilogo_datos() {
    return [
        {escena:"carro",hora:"16:02",lugar:"SOTANO / PLAZA 17",voz:"Sistema",texto:"Alan abre la puerta del carro. En el asiento del copiloto hay una bolsa de farmacia: las medicinas de la madre de Leo."},
        {escena:"carro",hora:"16:02",lugar:"SOTANO / PLAZA 17",voz:"Sistema",texto:"Alan deja la credencial de Leo sobre el tablero. En la foto, Leo sonrie con dos cafes en la mano.",si:"credencial"},
        {escena:"carro",hora:"16:03",lugar:"SOTANO / PLAZA 17",voz:"Alan",texto:"Vamos... vamos...",opciones:[{t:"Girar la llave",ir:"arranque_1",marca:""}]},
        {escena:"carro",hora:"16:03",lugar:"SOTANO / PLAZA 17",voz:"Sistema",texto:"El motor tose y se apaga. Algo golpea la ventanilla trasera.",et:"arranque_1",opciones:[{t:"Girar la llave otra vez",ir:"arranque_2",marca:""}]},
        {escena:"carro",hora:"16:03",lugar:"SOTANO / PLAZA 17",voz:"Sistema",texto:"Una mano ensangrentada resbala por el cristal. El motor gira, gira... y arranca.",et:"arranque_2"},
        {escena:"salida",hora:"16:05",lugar:"SALIDA DE EMERGENCIA / PARQUEADERO B",voz:"Sistema",texto:"Alan acelera hacia la salida de emergencia. La reja cede al tercer golpe. Afuera llueve."},
        {escena:"viaje",hora:"16:10",lugar:"LA CIUDAD",voz:"Radio",texto:"...zona de cuarentena ampliada. Los residentes del centro deben permanecer en sus casas. Los equipos de emergencia no dan abasto..."},
        {escena:"viaje",hora:"16:12",lugar:"LLAMADA A CASA",voz:"Alan",texto:"Sofia. Soy yo. Estoy bien. Voy de camino. Cierra con llave y no le abras a nadie mas que a mi."},
        {escena:"viaje",hora:"16:12",lugar:"LLAMADA A CASA",voz:"Sofia / llamada",texto:"Alan... gracias a Dios. Te espero. Date prisa."},
        {escena:"control",hora:"16:24",lugar:"CONTROL MILITAR",voz:"Soldado",texto:"Alto! Baje la ventanilla. Viene de la zona de LabGit?",
            opciones:[{t:"Decir la verdad",ir:"verdad",marca:""},{t:"Mentir",ir:"mentira",marca:""}]},
        {escena:"control",hora:"16:25",lugar:"CONTROL MILITAR",voz:"Alan",texto:"Si. Sali del edificio. No estoy herido.",et:"verdad"},
        {escena:"control",hora:"16:25",lugar:"CONTROL MILITAR",voz:"Soldado",texto:"Entonces usted no vio nada, entendido? Siga recto y no se detenga por nada.",ir:"control_fin"},
        {escena:"control",hora:"16:25",lugar:"CONTROL MILITAR",voz:"Alan",texto:"No. Vengo del norte, de casa de mi suegra.",et:"mentira"},
        {escena:"control",hora:"16:25",lugar:"CONTROL MILITAR",voz:"Soldado",texto:"Con ese parachoques? ...Siga. Y no se detenga por nada."},
        {escena:"control",hora:"16:26",lugar:"CONTROL MILITAR",voz:"Sistema",texto:"La barrera se levanta. Por el retrovisor, los soldados cierran la calle detras de el.",et:"control_fin"},
        {escena:"casa",hora:"16:40",lugar:"CASA DE ALAN",voz:"Sistema",texto:"La puerta se abre antes de que Alan llame. Sofia lo abraza sin decir nada durante mucho rato."},
        {escena:"casa",hora:"16:41",lugar:"CASA DE ALAN",voz:"Sofia",texto:"Estas aqui... Cuando dejaron de llegar tus mensajes pense que... No vuelvas a asustarme asi."},
        {escena:"casa",hora:"16:41",lugar:"CASA DE ALAN",voz:"Alan",texto:"Te dije que volveria. No pude traer a Leo conmigo."},
        {escena:"casa",hora:"16:42",lugar:"CASA DE ALAN",voz:"Alan",texto:"Me devolvio las llaves, Sofia. Y me dejo esto: su credencial, con la foto de nuestro primer dia.",si:"credencial"},
        {escena:"casa",hora:"16:42",lugar:"CASA DE ALAN",voz:"Sofia",texto:"Entonces lo vamos a recordar asi, sonriendo. Y el cafe que te debia... lo tomamos por el.",si:"credencial"},
        {escena:"casa",hora:"16:42",lugar:"CASA DE ALAN",voz:"Sofia",texto:"Ven. No tienes que contarmelo ahora. Primero vamos a cerrar la puerta. Estoy contigo.",si:"!credencial"},
        {escena:"casa",hora:"16:43",lugar:"CASA DE ALAN",voz:"Sofia",texto:"Esta manana me regalaste cinco minutos. Ahora me debes todos los demas.",si:"marca:desayuno"},
        {escena:"casa",hora:"16:43",lugar:"CASA DE ALAN",voz:"Sofia",texto:"Y me debes una cena, recuerdas? Cocinas tu. Sin computador en la mesa.",si:"!marca:desayuno"},
        {escena:"noticias",hora:"21:00",lugar:"NOTICIAS DE LA NOCHE",voz:"Television",texto:"LabGit atribuye el incidente a una fuga quimica en su planta de I+D. El director general, German Augusto Osorio..."},
        {escena:"noticias",hora:"21:00",lugar:"NOTICIAS DE LA NOCHE",voz:"Television",texto:"...fue hallado sin vida en su despacho. La policia no descarta que hubiera sellado el edificio desde dentro.",si:"director"},
        {escena:"noticias",hora:"21:00",lugar:"NOTICIAS DE LA NOCHE",voz:"Television",texto:"...no ha sido localizado. La empresa no responde a las preguntas sobre el 'Proyecto R.P.D.'.",si:"!director"},
        {escena:"noticias",hora:"21:02",lugar:"CASA DE ALAN",voz:"Sistema",texto:"Sofia apaga el televisor. Afuera, las sirenas continuan. Por esta noche, han vuelto a encontrarse."},
        {escena:"movil",hora:"23:58",lugar:"NUMERO DESCONOCIDO",voz:"Desconocido",texto:"Sabemos que salio del edificio, ingeniero Miller. Tenemos que hablar de lo que vio. - Proyecto COMPILA",corte:true}
    ];
}

// ------------------------------------------------------------------------------------------
// Motor del guion
// ------------------------------------------------------------------------------------------
/// Primera y ultima linea de una escena (bloque contiguo): los indices se calculan, no se fijan a mano.
function tlc_prologo_rango(_p,_escena) {
    var _a=-1,_b=-1;
    for(var _i=0;_i<array_length(_p.lineas);_i++)if(_p.lineas[_i].escena==_escena){if(_a<0)_a=_i;_b=_i;}
    return [_a,_b];
}
/// Indice de la linea con esa etiqueta, o -1.
function tlc_guion_indice(_p,_et) {
    for(var _i=0;_i<array_length(_p.lineas);_i++)if(variable_struct_exists(_p.lineas[_i],"et") && _p.lineas[_i].et==_et)return _i;
    return -1;
}
/// El director cayo en esta partida (para las noticias del epilogo).
function tlc_prologo_director() {
    return variable_global_exists("enemigos") && is_struct(global.enemigos) && variable_struct_exists(global.enemigos,"director_boss")
        && global.enemigos.director_boss.vida<=0;
}
/// La linea se muestra (su condicion "si" se cumple).
function tlc_guion_cumple(_p,_l) {
    if(!variable_struct_exists(_l,"si"))return true;
    var _c=_l.si,_neg=string_char_at(_c,1)=="!";
    if(_neg)_c=string_delete(_c,1,1);
    var _v=false;
    if(_c=="credencial")_v=variable_global_exists("llaves") && variable_struct_exists(global.llaves,"credencial_leo") && global.llaves.credencial_leo==true;
    else if(_c=="director")_v=tlc_prologo_director();
    else if(string_pos("marca:",_c)==1)_v=variable_struct_exists(_p.marcas,string_delete(_c,1,6));
    return _neg?!_v:_v;
}
/// Primera linea visible desde _n (salta las que no cumplen su condicion). Devuelve length si no queda ninguna.
function tlc_guion_desde(_p,_n) {
    if(_n<0)return array_length(_p.lineas);
    while(_n<array_length(_p.lineas) && !tlc_guion_cumple(_p,_p.lineas[_n]))_n++;
    return _n;
}
/// Linea que sigue a _i: su salto "ir" o la siguiente.
function tlc_guion_siguiente(_p,_i) {
    var _l=_p.lineas[_i];
    return tlc_guion_desde(_p,variable_struct_exists(_l,"ir")?tlc_guion_indice(_p,_l.ir):_i+1);
}
function tlc_guion_opciones(_l) {return variable_struct_exists(_l,"opciones")?_l.opciones:[];}
/// Un paso de lectura: revela letras, elige opcion (W/S o flechas) y con ENTER/ESPACIO completa o avanza.
/// Devuelve el indice de la siguiente linea cuando se avanza, o -1 si todavia no.
function tlc_guion_leer(_p) {
    _p.reloj++;_p.letras+=0.65;
    var _l=_p.lineas[_p.indice],_ops=tlc_guion_opciones(_l),_n=array_length(_ops);
    var _listo=_p.letras>=string_length(_l.texto);
    var _clic=tlc_raton_clic();   // v1.1: un clic hace lo mismo que ENTER
    if(_listo && _n>1) {
        if(keyboard_check_pressed(vk_up) || keyboard_check_pressed(ord("W")))_p.opcion=(_p.opcion+_n-1) mod _n;
        if(keyboard_check_pressed(vk_down) || keyboard_check_pressed(ord("S")))_p.opcion=(_p.opcion+1) mod _n;
    }
    if(_listo && _n>0) {
        // Las filas que dibuja tlc_prologo_opciones_draw: el ratón resalta y el clic elige esa opción.
        var _y=226-(_n*20+12),_m=tlc_raton_lista(_p.opcion,372,_y+6,620,20,20,_n);
        _p.opcion=_m.indice;
        if(_clic && !_m.elegir)_clic=false;   // con opciones, el clic solo cuenta sobre una de ellas
    }
    if(!keyboard_check_pressed(vk_enter) && !keyboard_check_pressed(vk_space) && !_clic)return -1;
    if(!_listo){_p.letras=string_length(_l.texto);return -1;}
    var _sig;
    if(_n>0) {
        var _o=_ops[clamp(_p.opcion,0,_n-1)];
        if(_o.marca!="")variable_struct_set(_p.marcas,_o.marca,true);
        _sig=tlc_guion_desde(_p,tlc_guion_indice(_p,_o.ir));
    } else _sig=tlc_guion_siguiente(_p,_p.indice);
    _p.opcion=0;
    return _sig;
}
/// Pasa a la linea _n: corte a negro con la hora si cambia la escena (o la linea lo pide); activa casa y lobby jugables.
function tlc_prologo_ir(_p,_n) {
    if(_n>=array_length(_p.lineas)){tlc_prologo_fin();return;}
    var _nueva=_p.lineas[_n],_cambia=_nueva.escena!=_p.lineas[_p.indice].escena || (variable_struct_exists(_nueva,"corte") && _nueva.corte);
    _p.indice=_n;_p.letras=0;_p.espera=8;_p.opcion=0;
    if(_cambia)_p.trans=tlc_prologo_trans_total();
    if(room!=rm_final) {
        if(_nueva.escena=="casa" && !_p.casa.salida)_p.casa.activa=true;
        if(_nueva.escena=="lobby" && !_p.lobby.hecho)_p.lobby.activa=true;
    }
}
function tlc_prologo_trans_total() {return 75;}

function tlc_prologo_iniciar() {
    global.prologo={lineas:tlc_prologo_datos(),indice:0,letras:0,reloj:0,espera:12,pausa:false,saltar:false,fin:false,
        casa:tlc_casa_iniciar(),lobby:tlc_lobby_iniciar(),marcas:{},opcion:0,trans:tlc_prologo_trans_total()};
    global.prologo.casa.activa=false;   // 0.85: primero el despertador; la casa se juega al llegar a su escena
}
function tlc_epilogo_iniciar() {
    tlc_prologo_iniciar();
    // Las elecciones del prologo no se guardan con la partida; el desayuno se recuerda en las llaves (global.llaves).
    if(variable_global_exists("llaves") && variable_struct_exists(global.llaves,"prologo_desayuno") && global.llaves.prologo_desayuno==true)
        global.prologo.marcas.desayuno=true;
    global.prologo.lineas=tlc_epilogo_datos();
    global.prologo.indice=tlc_guion_desde(global.prologo,0);
}
function tlc_prologo_fin() {
    if(room==rm_final){global.prologo.fin=true;return;}
    // La eleccion del desayuno se recuerda para el epilogo.
    if(variable_global_exists("llaves") && is_struct(global.llaves) && variable_struct_exists(global.prologo.marcas,"desayuno"))
        variable_struct_set(global.llaves,"prologo_desayuno",true);
    global.prologo=undefined;
    global.entrada_usada=true;global.input_locked=true;global.cambio_room=true;
    room_goto(rm_piso3);
}
function tlc_prologo_step() {
    global.input_locked=true;global.entrada_usada=true;
    var _p=global.prologo;
    if(_p.fin) {
        if(keyboard_check_pressed(vk_enter) || tlc_raton_clic()){global.prologo=undefined;room_goto(rm_inicio);}
        return;
    }
    if(_p.espera>0){_p.espera--;return;}
    if(_p.saltar) {
        if(keyboard_check_pressed(vk_escape) || tlc_raton_atras())_p.saltar=false;
        else if(keyboard_check_pressed(vk_enter) || tlc_raton_clic())tlc_prologo_fin();
        return;
    }
    if(keyboard_check_pressed(vk_escape) || tlc_raton_atras()){_p.pausa=!_p.pausa;return;}   // v1.1: o clic derecho
    if(_p.pausa) {
        if(keyboard_check_pressed(ord("M"))){global.prologo=undefined;room_goto(rm_inicio);}
        return;
    }
    if(keyboard_check_pressed(vk_tab)){_p.saltar=true;return;}
    // Corte a negro con la hora: ENTER lo acorta.
    if(_p.trans>0) {
        _p.trans--;_p.reloj++;
        if(keyboard_check_pressed(vk_enter) || keyboard_check_pressed(vk_space) || tlc_raton_clic())_p.trans=min(_p.trans,12);
        return;
    }
    if(_p.casa.activa){tlc_casa_step(_p);return;}
    if(_p.lobby.activa){tlc_lobby_step(_p);return;}
    var _sig=tlc_guion_leer(_p);
    if(_sig>=0)tlc_prologo_ir(_p,_sig);
}

// ------------------------------------------------------------------------------------------
// Dibujo
// ------------------------------------------------------------------------------------------
function tlc_prologo_persona(_x,_y,_color) {
    draw_set_color(make_color_rgb(16,20,26));draw_ellipse(_x-12,_y-3,_x+12,_y+5,false);
    draw_set_color(_color);draw_rectangle(_x-7,_y-34,_x+7,_y-10,false);
    draw_set_color(make_color_rgb(211,176,147));draw_circle(_x,_y-42,7,false);
    draw_set_color(make_color_rgb(32,36,48));
    draw_rectangle(_x-6,_y-10,_x-1,_y,false);draw_rectangle(_x+1,_y-10,_x+6,_y,false);
}
/// Oficina de Alan (fondo comun de trabajo, simulacro, visita y brote).
function tlc_prologo_oficina(_rojo,_tiempo) {
    draw_set_color(_rojo?make_color_rgb(68,32,36):make_color_rgb(49,65,74));draw_rectangle(40,55,600,167,false);
    draw_set_color(make_color_rgb(14,26,34));
    for(var _i=0;_i<5;_i++)draw_rectangle(65+_i*111,70,145+_i*111,135,false);
    draw_set_color(make_color_rgb(42,48,55));draw_rectangle(0,167,640,230,false);
    draw_set_color(make_color_rgb(91,92,78));draw_rectangle(255,162,390,180,false);
    draw_rectangle(260,180,266,213,false);draw_rectangle(380,180,386,213,false);
    draw_set_color(c_black);draw_rectangle(310,130,355,161,false);
    draw_set_color(_rojo?c_red:c_aqua);draw_rectangle(314,134,351,156,false);
}
function tlc_prologo_decorado(_escena,_tiempo) {
    var _final=room==rm_final;
    draw_set_color(make_color_rgb(20,29,39));draw_rectangle(0,0,640,230,false);
    switch(_escena) {
        case "alarma":   // dormitorio a oscuras: cama, ventana gris y el despertador
            tlc_visual_rect(0,50,640,180,18,20,26);
            tlc_visual_rect(420,70,120,80,70,78,90);tlc_visual_rect(478,70,4,80,30,34,40);
            draw_set_alpha(0.12);tlc_visual_rect(380,150,200,80,160,170,190);draw_set_alpha(1);
            tlc_visual_rect(90,150,260,60,52,56,74);tlc_visual_rect(90,140,70,22,200,198,190);   // cama y almohada
            tlc_visual_rect(150,150,200,40,70,80,110);                                            // manta
            tlc_visual_rect(370,170,44,30,40,30,24);tlc_visual_rect(376,174,32,12,10,10,10);       // mesilla y reloj
            draw_set_color(((_tiempo div 30) mod 2)==0?make_color_rgb(230,40,30):make_color_rgb(110,20,15));
            draw_text_transformed(379,175,"06:58",0.7,0.7,0);
            break;
        case "casa":
            draw_set_color(_final?make_color_rgb(34,32,36):make_color_rgb(74,72,69));draw_rectangle(0,50,640,170,false);
            draw_set_color(_final?make_color_rgb(60,46,36):make_color_rgb(112,86,66));draw_rectangle(0,170,640,230,false);
            draw_set_color(_final?make_color_rgb(30,40,58):make_color_rgb(171,198,197));draw_rectangle(70,62,185,145,false);
            if(!_final){draw_set_color(make_color_rgb(238,197,119));draw_circle(154,90,17,false);}
            else {draw_set_alpha(0.25);draw_set_color(make_color_rgb(255,190,110));draw_circle(500,120,90,false);draw_set_alpha(1);}   // lampara
            draw_set_color(make_color_rgb(51,61,67));draw_rectangle(125,62,130,145,false);
            draw_set_color(make_color_rgb(69,100,91));draw_roundrect(410,139,585,194,false);
            // En el epilogo, juntos; por la manana, uno a cada lado de la mesa.
            tlc_alan_pose("right",_final?300:263,206,2.6);
            tlc_cine_spr(spr_sofia_left,_final?318:347,206,2.6,0,1);
            draw_set_color(make_color_rgb(137,105,74));draw_rectangle(279,168,332,181,false);
            draw_rectangle(282,181,286,207,false);draw_rectangle(325,181,329,207,false);
            draw_set_color(c_white);draw_rectangle(291,160,299,168,false);draw_rectangle(313,160,321,168,false);
            break;
        case "viaje":tlc_prologo_auto(_tiempo);break;
        case "control":   // noche, lluvia, barrera militar y luces azules
            tlc_prologo_auto(_tiempo);
            tlc_visual_rect(180,128,280,8,200,180,40);for(var _k=0;_k<7;_k++)tlc_visual_rect(186+_k*40,128,18,8,30,30,30);
            tlc_prologo_persona(250,150,make_color_rgb(70,82,58));tlc_prologo_persona(400,150,make_color_rgb(70,82,58));
            var _az=((_tiempo div 15) mod 2)==0;
            draw_set_alpha(0.16);tlc_visual_rect(0,50,640,180,_az?40:200,_az?70:30,_az?230:30);draw_set_alpha(1);
            break;
        case "parqueadero":case "carro":case "salida":
            draw_set_color(make_color_rgb(42,56,69));
            for(var _i=0;_i<9;_i++)draw_rectangle(_i*80,75-(_i mod 3)*15,_i*80+55,151,false);
            draw_set_color(make_color_rgb(31,34,42));draw_rectangle(0,151,640,230,false);
            draw_set_color(make_color_rgb(193,186,145));for(var _i=0;_i<9;_i++)draw_rectangle(_i*90,211,_i*90+42,214,false);
            var _cx=_escena=="salida"?245+((_tiempo*4) mod 260):245;
            draw_set_color(make_color_rgb(56,110,128));draw_roundrect(_cx,166,_cx+129,201,false);
            draw_rectangle(_cx+30,151,_cx+96,179,false);
            draw_set_color(make_color_rgb(151,182,190));draw_rectangle(_cx+38,155,_cx+88,171,false);
            draw_set_color(c_black);draw_circle(_cx+27,200,10,false);draw_circle(_cx+102,200,10,false);
            draw_set_color(c_white);draw_rectangle(_cx+121,178,_cx+129,184,false);
            if(_escena=="parqueadero") {   // garita con el vigilante
                tlc_visual_rect(470,110,90,70,60,70,76);tlc_visual_rect(480,120,70,30,150,170,160);
                tlc_prologo_persona(515,176,make_color_rgb(40,50,90));
                tlc_visual_rect(420,140,200,6,200,40,40);
                draw_set_color(c_white);draw_text(103,90,"-1");
            } else {
                draw_set_color(make_color_rgb(75,85,90));draw_rectangle(110,54,139,224,false);
                draw_set_color(c_white);draw_text(460,174,"PLAZA 17");
                if(_escena=="carro" && ((_tiempo div 40) mod 3)==0) {   // algo golpea el cristal
                    draw_set_color(make_color_rgb(120,20,20));draw_rectangle(_cx+40,158,_cx+52,170,false);
                }
                if(_escena=="salida") {   // reja de emergencia y chispas
                    tlc_visual_rect(560,90,12,130,90,96,100);for(var _k=0;_k<6;_k++)tlc_visual_rect(560,96+_k*20,60,4,90,96,100);
                    draw_set_color(make_color_rgb(255,210,90));for(var _k=0;_k<8;_k++)draw_point(560+((_k*37+_tiempo*5) mod 50),120+((_k*23+_tiempo*3) mod 80));
                }
            }
            break;
        case "lobby":
            draw_set_color(make_color_rgb(49,65,74));draw_rectangle(40,55,600,167,false);
            draw_set_color(make_color_rgb(14,26,34));for(var _i=0;_i<5;_i++)draw_rectangle(65+_i*111,70,145+_i*111,135,false);
            draw_set_color(make_color_rgb(42,48,55));draw_rectangle(0,167,640,230,false);
            draw_set_color(make_color_rgb(79,101,105));draw_rectangle(410,152,578,202,false);
            tlc_alan_pose("right",245,214,2.6);tlc_cine_spr(spr_leo_humano_left,320,214,2.6,0,1);
            draw_set_color(c_white);draw_text(440,157,"RECEPCION");
            break;
        case "trabajo":tlc_prologo_oficina(false,_tiempo);tlc_alan_pose("up",322,214,2.6);break;
        case "simulacro":
            tlc_prologo_oficina(false,_tiempo);tlc_alan_pose("up",322,214,2.6);
            draw_set_alpha(0.1+0.08*max(0,sin(_tiempo/8)));tlc_visual_rect(0,50,640,180,255,150,30);draw_set_alpha(1);
            break;
        case "visita":
            tlc_prologo_oficina(false,_tiempo);tlc_alan_pose("right",270,214,2.6);
            tlc_cine_spr(spr_leo_humano_left,_tiempo>40 && ((_tiempo div 50) mod 4)==0?352:350,214,2.6,0,1);   // tose
            draw_set_color(make_color_rgb(230,220,200));draw_rectangle(330,180,336,190,false);   // cafe
            break;
        case "brote":
            tlc_prologo_oficina(true,_tiempo);tlc_alan_pose("up",322,214,2.6);
            draw_set_alpha(0.08+0.07*sin(_tiempo/15));draw_set_color(c_red);draw_rectangle(0,50,640,230,false);draw_set_alpha(1);
            break;
        case "noticias":   // salon de noche: el televisor ilumina a los dos
            tlc_visual_rect(0,50,640,180,16,16,22);
            tlc_visual_rect(240,80,160,96,30,30,34);tlc_visual_rect(248,88,144,80,60+((_tiempo div 6) mod 3)*12,80,110);
            draw_set_alpha(0.12);tlc_visual_rect(160,170,320,60,120,140,190);draw_set_alpha(1);
            tlc_alan_pose("up",300,226,2.6);tlc_cine_spr(spr_sofia_left,340,226,2.6,0,1);
            break;
        case "movil":   // un movil en la oscuridad
            tlc_visual_rect(0,50,640,180,6,8,10);
            tlc_visual_rect(268,60,104,164,24,24,28);tlc_visual_rect(274,74,92,136,18,26,38);
            tlc_visual_rect(274,74,92,14,30,44,62);
            for(var _k=0;_k<3;_k++)tlc_visual_rect(282,96+_k*34,(_k mod 2)==0?60:70,24,(_k mod 2)==0?40:50,(_k mod 2)==0?60:90,(_k mod 2)==0?80:70);
            if(((_tiempo div 20) mod 3)<2){draw_set_color(make_color_rgb(200,200,210));draw_text_transformed(286,190,"...",1,1,0);}
            break;
    }
}
/// Dentro del carro: parabrisas con lluvia y limpiaparabrisas, carretera que avanza, tablero y radio.
function tlc_prologo_auto(_t) {
    var _final=room==rm_final,_l=global.prologo.lineas[global.prologo.indice];
    draw_rectangle_colour(0,50,640,150,make_color_rgb(40,50,62),make_color_rgb(40,50,62),make_color_rgb(70,72,74),make_color_rgb(70,72,74),false);
    for(var _i=0;_i<10;_i++) {
        var _bx=((_i*97-_t*3) mod 760+760) mod 760-60,_bh=40+((_i*37) mod 50);
        tlc_visual_rect(_bx,150-_bh,54,_bh,32,38,46);
        if((_i mod 3)!=0)tlc_visual_rect(_bx+10,160-_bh,6,6,140,120,70);
    }
    draw_set_color(make_color_rgb(34,36,40));
    draw_triangle(250,150,390,150,640,230,false);draw_triangle(250,150,640,230,0,230,false);
    draw_set_color(make_color_rgb(200,190,140));
    for(var _k=0;_k<5;_k++) {
        var _p=frac(_k*0.2+_t*0.012),_y=150+_p*80,_w=2+_p*8,_h=2+_p*10;
        draw_rectangle(320-_w/2,_y,320+_w/2,_y+_h,false);
    }
    if(_final || string_pos("ambulancia",_l.texto)>0) {
        var _az=((_t div 12) mod 2)==0;
        draw_set_alpha(0.14);tlc_visual_rect(0,50,640,180,_az?40:200,_az?60:20,_az?220:20);draw_set_alpha(1);
    }
    draw_set_color(make_color_rgb(150,170,190));draw_set_alpha(0.5);
    for(var _k=0;_k<60;_k++)draw_point((_k*83) mod 640,52+((_k*47+_t) mod 140));
    draw_set_alpha(1);
    var _a=180-170*abs(sin(_t/45));
    draw_set_color(make_color_rgb(14,14,16));
    draw_line_width(210,226,210+lengthdir_x(220,_a),226+lengthdir_y(220,_a)*0.5,3);
    draw_line_width(440,226,440+lengthdir_x(200,_a),226+lengthdir_y(200,_a)*0.5,3);
    tlc_visual_rect(0,196,640,34,18,18,20);tlc_visual_rect(0,196,640,3,40,40,44);
    draw_set_color(make_color_rgb(30,30,34));for(var _k=0;_k<3;_k++)draw_circle(190,248,48-_k,true);
    draw_line_width(150,230,230,230,4);
    tlc_visual_rect(380,204,110,18,8,20,14);
    draw_set_color(make_color_rgb(90,200,120));
    var _radio=_final?"SIN SENAL":"98.4 FM  NOTICIAS";
    if(!_final && variable_struct_exists(global.prologo.marcas,"musica"))_radio="104.1 FM  CLASICOS";
    draw_text_transformed(386,207,_radio,0.7,0.7,0);
}
/// Corte a negro: la hora grande, la fecha y el lugar; despues, la escena aparece.
function tlc_prologo_trans_draw(_p) {
    if(_p.trans<=0)return;
    var _l=_p.lineas[_p.indice],_t=_p.trans,_tot=tlc_prologo_trans_total();
    var _a=_t>15?min(1,(_tot-_t)/8+0.6):_t/15;
    draw_set_alpha(clamp(_a,0,1));draw_set_color(c_black);draw_rectangle(0,0,640,360,false);
    if(_t>15) {
        var _b=min(1,(_tot-_t)/14)*min(1,(_t-15)/10);
        draw_set_alpha(_b);draw_set_halign(fa_center);draw_set_valign(fa_middle);
        draw_set_color(make_color_rgb(225,214,170));draw_text_transformed(320,150,_l.hora,2.4,2.4,0);
        draw_set_color(make_color_rgb(150,30,26));draw_line(250,180,390,180);
        draw_set_color(make_color_rgb(150,146,136));draw_text_transformed(320,198,"5 DE NOVIEMBRE",0.85,0.85,0);
        draw_set_color(make_color_rgb(190,186,176));draw_text(320,224,_l.lugar);
        draw_set_halign(fa_left);draw_set_valign(fa_top);
    }
    draw_set_alpha(1);draw_set_color(c_white);
}
/// Opciones de la linea actual (cuando el texto ya esta completo): panel a la derecha, sobre la caja de texto.
function tlc_prologo_opciones_draw(_p) {
    var _l=_p.lineas[_p.indice],_ops=tlc_guion_opciones(_l);
    if(array_length(_ops)==0 || _p.letras<string_length(_l.texto))return;
    var _h=array_length(_ops)*20+12,_y=226-_h;
    draw_set_alpha(0.92);draw_set_color(make_color_rgb(8,14,20));draw_rectangle(372,_y,620,224,false);draw_set_alpha(1);
    draw_set_color(make_color_rgb(150,30,26));draw_line(372,_y,620,_y);
    for(var _i=0;_i<array_length(_ops);_i++) {
        draw_set_color(_i==_p.opcion?make_color_rgb(225,214,170):make_color_rgb(120,126,124));
        draw_text(384,_y+8+_i*20,(_i==_p.opcion?"> ":"  ")+_ops[_i].t);
    }
}
function tlc_prologo_draw() {
    // Tras omitir o salir, global.prologo queda libre mientras se procesa room_goto.
    if(is_undefined(global.prologo))return;
    var _p=global.prologo,_l=_p.lineas[_p.indice];
    if(_p.casa.activa){tlc_casa_draw(_p);tlc_prologo_opciones_draw(_p);tlc_prologo_trans_draw(_p);return;}
    if(_p.lobby.activa){tlc_lobby_draw(_p);tlc_prologo_opciones_draw(_p);tlc_prologo_trans_draw(_p);return;}
    if(_p.fin) {
        draw_set_alpha(1);draw_set_halign(fa_center);draw_set_valign(fa_top);
        draw_set_color(make_color_rgb(8,14,20));draw_rectangle(0,0,640,360,false);
        draw_set_color(make_color_rgb(225,214,170));draw_text_transformed(320,18,"THE LAST COMPILER",1.4,1.4,0);
        draw_set_color(make_color_rgb(150,30,26));draw_line(220,44,420,44);
        draw_set_color(c_white);draw_text(320,52,"ALAN HA VUELTO A CASA");
        // v1.1: rango del final. Se calcula una vez y el mejor queda en el perfil (Extras).
        if(!variable_struct_exists(_p,"rango")){_p.rango=tlc_rango();_p.record=tlc_rango_registrar(_p.rango);}
        var _r=_p.rango,_resumen=tlc_resumen_final();
        draw_set_halign(fa_left);draw_set_color(c_gray);draw_text_transformed(40,80,"RESUMEN DE ESTA PARTIDA",0.85,0.85,0);
        for(var _i=0;_i<array_length(_resumen);_i++) {
            draw_set_color(make_color_rgb(133,205,182));draw_text_transformed(40,100+_i*21,_resumen[_i][0],0.75,0.75,0);
            draw_set_color(c_white);draw_text_transformed(162,100+_i*21,_resumen[_i][1],0.7,0.7,0);   // v1.1: sin pisar etiquetas ni el circulo
        }
        draw_set_color(c_gray);
        draw_text_transformed(40,262,"Puntos: hackeos "+string(_r.hack)+"/40 tiempo "+string(_r.tiempo)+"/25 guardados "+string(_r.guardados)+"/15 coleccion "+string(_r.coleccion)+"/20 = "+string(_r.total)+"/100",0.68,0.68,0);
        draw_set_halign(fa_center);
        draw_text_transformed(548,84,"RANGO",0.85,0.85,0);
        draw_set_color(make_color_rgb(150,30,26));draw_circle(548,168,62,true);draw_circle(548,168,61,true);draw_circle(548,168,60,true);
        draw_set_color(make_color_rgb(225,214,170));draw_text_transformed(548,136,_r.letra,4,4,0);
        draw_set_color(c_white);draw_text_transformed(548,236,_r.titulo,0.8,0.8,0);
        draw_set_color(make_color_rgb(133,205,182));
        draw_text_transformed(548,252,_p.record?"Nuevo mejor rango":"Mejor rango: "+global.perfil.mejor_rango,0.75,0.75,0);
        draw_set_color(c_gray);
        draw_text_transformed(320,300,"Gracias por jugar",0.85,0.85,0);
        draw_text_transformed(320,322,"ENTER o clic - Volver al titulo",0.85,0.85,0);
        draw_set_halign(fa_left);draw_set_color(c_white);return;
    }
    draw_set_alpha(1);draw_set_halign(fa_left);draw_set_valign(fa_top);
    tlc_prologo_decorado(_l.escena,_p.reloj);
    draw_set_color(make_color_rgb(8,14,20));draw_rectangle(0,0,640,49,false);draw_rectangle(0,230,640,360,false);
    draw_set_color(make_color_rgb(133,205,182));draw_text(22,12,_l.hora+"  /  "+_l.lugar);
    draw_set_color(c_gray);draw_text(22,32,room==rm_final?"THE LAST COMPILER / EPILOGO":"THE LAST COMPILER / PROLOGO");
    draw_set_color(c_aqua);draw_text(24,240,_l.voz=="Sistema"?"":_l.voz);
    draw_set_color(_l.voz=="Sistema"?make_color_rgb(190,186,176):c_white);
    draw_text_ext(24,263,string_copy(_l.texto,1,floor(_p.letras)),17,590);
    draw_set_color(c_gray);
    draw_text(24,330,array_length(tlc_guion_opciones(_l))>1?"W/S o raton: elegir   ENTER o clic: confirmar   ESC: pausa   TAB: omitir":"ENTER o clic: seguir   ESC o clic dcho.: pausa   TAB: omitir");
    tlc_prologo_opciones_draw(_p);
    if(_p.pausa || _p.saltar) {
        draw_set_color(c_black);draw_set_alpha(.9);draw_rectangle(70,93,570,221,false);draw_set_alpha(1);
        draw_set_color(c_white);draw_text(95,113,_p.saltar?(room==rm_final?"Omitir el epilogo y ver el cierre?":"Omitir la introduccion e ir a la oficina?"):"PAUSA");
        // v1.1: una opción por línea (en una sola se salía del recuadro).
        draw_text(95,150,_p.saltar?"ENTER o clic: omitir":"ESC o clic derecho: reanudar");
        draw_text(95,176,_p.saltar?"ESC o clic derecho: seguir leyendo":"M: volver al titulo");
    }
    tlc_prologo_trans_draw(_p);
    draw_set_color(c_white);draw_set_alpha(1);draw_set_halign(fa_left);draw_set_valign(fa_top);
}

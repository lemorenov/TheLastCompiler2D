
// ========================================
// THE LAST COMPILER 2D
// scr_generar_hackeo — motor de retos de las cerraduras (0.64; semestres en 0.73)
// Las 460 preguntas (23 materias de la malla) estan en scr_tlc_banco, generado por
// tools/generar_hackeos.py desde tools/hackeos/malla.py.
// ========================================

/// Nivel de los retos = dificultad de la partida (0 Facil, 1 Normal, 2 Dificil, 3 Profesional).
function tlc_hack_nivel() {
    if(!variable_global_exists("super") || !is_struct(global.super) || !variable_struct_exists(global.super,"dificultad"))return 1;
    return clamp(floor(global.super.dificultad),0,3);
}
/// Semestre elegido al empezar (1-9). Solo salen materias de los semestres 1..N.
function tlc_hack_semestre() {
    if(!variable_global_exists("super") || !is_struct(global.super) || !variable_struct_exists(global.super,"semestre"))return 9;
    return clamp(floor(global.super.semestre),1,9);
}
function tlc_hack_tema_permitido(_tema) {
    return tlc_banco_semestre(_tema)<=tlc_hack_semestre();
}
function tlc_hack_filtrar(_temas) {
    var _r=[];
    for(var _i=0;_i<array_length(_temas);_i++)if(tlc_hack_tema_permitido(_temas[_i]))array_push(_r,_temas[_i]);
    return _r;
}
/// Materia de una cerradura: la preferida (la del profesor) si el semestre la cubre; si no, una
/// permitida del piso; si el piso no tiene ninguna, cualquiera permitida (Fundamentos siempre lo esta).
function tlc_hack_elegir_tema(_pref="",_sala="") {
    if(_pref!="" && tlc_hack_tema_permitido(_pref))return _pref;
    var _l=_sala==""?[]:tlc_hack_filtrar(tlc_banco_temas_sala(_sala));
    if(array_length(_l)==0)_l=tlc_hack_filtrar(tlc_banco_temas());
    if(array_length(_l)==0)return "fundamentos";
    return _l[irandom(array_length(_l)-1)];
}
function tlc_hack_nivel_nombre(_nivel) {
    var _n=["Facil","Normal","Dificil","Profesional"];
    return _n[clamp(_nivel,0,3)];
}

/// Saca un reto de la materia indicada (o de una al azar). Dentro de una partida no se repite
/// un reto de la misma materia y nivel hasta agotar sus cinco.
function scr_generar_hackeo(_tema="") {
    tlc_init();
    _tema=tlc_hack_elegir_tema(_tema);
    var _nivel=tlc_hack_nivel(),_banco=tlc_banco_tema(_tema),_lista=_banco.niveles[_nivel];
    if(!is_struct(global.hack_bolsa))global.hack_bolsa={};   // partidas antiguas guardaban un arreglo
    var _clave=_tema+"_"+string(_nivel);
    var _bolsa=variable_struct_exists(global.hack_bolsa,_clave)?variable_struct_get(global.hack_bolsa,_clave):[];
    if(array_length(_bolsa)==0) {
        _bolsa=array_create(array_length(_lista));
        for(var _i=0;_i<array_length(_lista);_i++)_bolsa[_i]=_i;
        _bolsa=tlc_hack_barajar(_bolsa);
    }
    var _indice=_bolsa[array_length(_bolsa)-1];
    var _resto=array_create(array_length(_bolsa)-1);
    for(var _i=0;_i<array_length(_resto);_i++)_resto[_i]=_bolsa[_i];
    variable_struct_set(global.hack_bolsa,_clave,_resto);
    global.hack_ultimo=_indice;
    return tlc_hack_preparar(_lista[_indice],_banco.nombre,_tema,_nivel);
}
function tlc_hack_barajar(_a) {
    for(var _i=array_length(_a)-1;_i>0;_i--) {
        var _j=irandom(_i),_t=_a[_i];_a[_i]=_a[_j];_a[_j]=_t;
    }
    return _a;
}
/// Convierte una pregunta del banco en el reto que guarda la puerta: baraja opciones o pasos,
/// calcula la respuesta correcta y lleva la cuenta de intentos para las pistas.
function tlc_hack_preparar(_q,_nombre,_tema,_nivel) {
    var _r={modo:_q.modo,tema:_nombre,materia:_tema,nivel:_nivel,pregunta:_q.pregunta,
        pista:_q.pista,explicacion:_q.explicacion,correcta:1,solucion:"",acepta:[],intentos:0};
    if(_q.modo=="terminal") {
        _r.opciones=["","",""];_r.errores=["","",""];_r.solucion=_q.solucion;
        _r.acepta=array_create(array_length(_q.acepta));
        for(var _i=0;_i<array_length(_q.acepta);_i++)_r.acepta[_i]=_q.acepta[_i];
        return _r;
    }
    var _n=array_length(_q.opciones),_ids=array_create(_n);
    for(var _i=0;_i<_n;_i++)_ids[_i]=_i;
    _ids=tlc_hack_barajar(_ids);
    // Un orden ya resuelto no es un reto: si el barajado deja los pasos en su sitio, se cruzan dos.
    if(_q.modo=="orden" && _ids[0]==0 && _ids[1]==1){var _t=_ids[0];_ids[0]=_ids[1];_ids[1]=_t;}
    _r.opciones=array_create(_n);_r.errores=array_create(_n,"");
    for(var _i=0;_i<_n;_i++)_r.opciones[_i]=_q.opciones[_ids[_i]];
    if(_q.modo=="seleccion") {
        for(var _i=0;_i<_n;_i++)if(_ids[_i]==0)_r.correcta=_i+1;
    } else {
        // solucion: en el orden correcto, la tecla (1..n) con la que aparece cada paso en pantalla.
        for(var _k=0;_k<_n;_k++)for(var _j=0;_j<_n;_j++)if(_ids[_j]==_k)_r.solucion+=string(_j+1);
    }
    return _r;
}
// ------------------------------------------------------------------------------------------
// 0.76: antibloqueo. Nadie se queda atascado en una cerradura, pero fallar sigue costando (ruido).
//   1er fallo: aviso. 2o: pista. 3o: la pregunta se simplifica. 4o en adelante: la solucion explicada.
// ------------------------------------------------------------------------------------------
/// Tercer fallo: la pregunta pasa a ser mas facil, sin cambiar de pregunta (sin "reroll").
///   escribir -> seleccion multiple con la respuesta y 3 respuestas de la misma materia;
///   ordenar  -> el primer paso queda colocado;
///   seleccion-> se descartan dos opciones incorrectas.
function tlc_hack_simplificar(_r) {
    if(variable_struct_exists(_r,"simplificada") && _r.simplificada)return "";
    _r.simplificada=true;
    var _modo=tlc_hack_modo(_r);
    if(_modo=="orden"){_r.fijos=1;return "AYUDA: el primer paso ya esta colocado.";}
    if(_modo=="seleccion") {
        var _malas=[];
        for(var _i=1;_i<=array_length(_r.opciones);_i++)if(_i!=_r.correcta)array_push(_malas,_i);
        _malas=tlc_hack_barajar(_malas);
        _r.descartadas=[_malas[0],_malas[1]];
        return "AYUDA: se descartaron dos opciones incorrectas.";
    }
    // Escribir: las alternativas salen de otras respuestas escritas de la misma materia.
    var _norm=[tlc_hack_normalizar(_r.solucion)];
    for(var _i=0;_i<array_length(_r.acepta);_i++)array_push(_norm,tlc_hack_normalizar(_r.acepta[_i]));
    var _pool=tlc_hack_respuestas_escritas(variable_struct_exists(_r,"materia")?_r.materia:"fundamentos");
    if(array_length(_pool)<3)_pool=tlc_hack_respuestas_escritas("fundamentos");
    _pool=tlc_hack_barajar(_pool);
    var _alt=[];
    for(var _i=0;_i<array_length(_pool) && array_length(_alt)<3;_i++) {
        var _n=tlc_hack_normalizar(_pool[_i]),_repetida=false;
        for(var _j=0;_j<array_length(_norm);_j++)if(_norm[_j]==_n)_repetida=true;
        if(!_repetida){array_push(_alt,_pool[_i]);array_push(_norm,_n);}
    }
    if(array_length(_alt)<3)return "";   // sin alternativas suficientes: sigue siendo escrita
    var _ops=[_r.solucion,_alt[0],_alt[1],_alt[2]],_ids=tlc_hack_barajar([0,1,2,3]);
    _r.opciones=array_create(4);_r.errores=array_create(4,"");
    for(var _i=0;_i<4;_i++){_r.opciones[_i]=_ops[_ids[_i]];if(_ids[_i]==0)_r.correcta=_i+1;}
    _r.modo="seleccion";_r.original="terminal";
    return "AYUDA: ahora puedes elegir entre cuatro respuestas.";
}
/// Respuestas escritas (solucion) de todos los niveles de una materia.
function tlc_hack_respuestas_escritas(_materia) {
    var _b=tlc_banco_tema(_materia),_r=[];
    if(is_undefined(_b))return _r;
    for(var _n=0;_n<array_length(_b.niveles);_n++)
        for(var _i=0;_i<array_length(_b.niveles[_n]);_i++)
            if(_b.niveles[_n][_i].modo=="terminal" && string_length(_b.niveles[_n][_i].solucion)<=60)array_push(_r,_b.niveles[_n][_i].solucion);
    return _r;
}
/// Opcion descartada por la ayuda (no se puede elegir).
function tlc_hack_descartada(_r,_opcion) {
    if(!variable_struct_exists(_r,"descartadas"))return false;
    for(var _i=0;_i<array_length(_r.descartadas);_i++)if(_r.descartadas[_i]==_opcion)return true;
    return false;
}
/// Pasos ya colocados por la ayuda (ordenar).
function tlc_hack_fijar(_r,_respuesta) {
    if(tlc_hack_modo(_r)!="orden" || !variable_struct_exists(_r,"fijos") || _r.fijos<=0)return _respuesta;
    var _f=string_copy(_r.solucion,1,_r.fijos);
    if(string_copy(_respuesta,1,_r.fijos)==_f)return _respuesta;
    var _resto="";
    for(var _i=1;_i<=string_length(_respuesta);_i++){var _c=string_char_at(_respuesta,_i);if(string_pos(_c,_f)==0)_resto+=_c;}
    return _f+_resto;
}
/// Registro de repaso: cada pregunta fallada (o puenteada) queda en ARCHIVOS con su respuesta y explicacion.
function tlc_hack_registrar(_r) {
    if(!variable_global_exists("hack_registro") || !is_array(global.hack_registro))global.hack_registro=[];
    for(var _i=0;_i<array_length(global.hack_registro);_i++)if(global.hack_registro[_i].p==_r.pregunta)return;
    if(array_length(global.hack_registro)>=60)array_delete(global.hack_registro,0,1);
    array_push(global.hack_registro,{t:variable_struct_exists(_r,"tema")?_r.tema:"Logica",p:_r.pregunta,
        s:tlc_hack_respuesta(_r),e:tlc_hack_explicacion(_r)});
}
/// Respuesta correcta en texto (la usan el Compendio de los profesores y la ayuda tras varios fallos).
function tlc_hack_respuesta(_reto) {
    var _modo=tlc_hack_modo(_reto);
    if(_modo=="seleccion")return string(_reto.correcta)+") "+_reto.opciones[_reto.correcta-1];
    if(_modo=="orden") {
        var _s="";
        for(var _i=1;_i<=string_length(_reto.solucion);_i++)_s+=(_i>1?" - ":"")+string_char_at(_reto.solucion,_i);
        return _s;
    }
    return _reto.solucion;
}

/// Retos fijos de los cajones de la oficina de Alan: el tutorial enseña las tres modalidades.
/// Linterna: elegir opción. Cuchillo: ordenar instrucciones. Llave del archivo: escribir en terminal.
/// 0.78: botin de un contenedor: "cajon:item:n" o "caja:item:n" -> {item, n, caja}; undefined si no lo es.
function tlc_botin(_contenido) {
    var _caja=string_pos("caja:",_contenido)==1,_cajon=string_pos("cajon:",_contenido)==1;
    if(!_caja && !_cajon)return undefined;
    var _resto=string_delete(_contenido,1,_caja?5:6),_p=string_pos(":",_resto);
    if(_p<=0)return {item:_resto,n:1,caja:_caja};
    return {item:string_copy(_resto,1,_p-1),n:max(1,real(string_delete(_resto,1,_p))),caja:_caja};
}
function tlc_reto_cajon(_contenido) {
    switch(_contenido) {
        case "linterna":
            return {modo:"seleccion",tema:"Logica",pregunta:"La linterna enciende si hay bateria Y el interruptor esta activado.",
                opciones:["bateria || interruptor","bateria && interruptor","!bateria"],correcta:2,
                errores:["OR (||) encenderia con una sola condicion.","","Negar la bateria la dejaria sin energia."],
                solucion:"",explicacion:"AND (&&): las dos condiciones deben ser verdaderas para que encienda."};
        case "cuchillo":
            return {modo:"orden",tema:"Programacion",pregunta:"Ordena los pasos para abrir el cajon de forma segura.",
                opciones:["Abrir el cajon","Validar el codigo","Leer el codigo del teclado"],correcta:1,
                errores:["Entrada, proceso y salida.","Entrada, proceso y salida.","Entrada, proceso y salida."],
                solucion:"321",explicacion:"Primero se leen los datos (entrada), luego se validan (proceso) y al final se actua (salida)."};
        case "llave_archivo":
            return {modo:"terminal",tema:"Pseudocodigo",pregunta:"intentos <- 1; intentos <- intentos + 1. Escribe el valor final de intentos.",
                opciones:["","",""],correcta:1,errores:["","",""],
                solucion:"2",explicacion:"La asignacion lee el valor actual (1), le suma 1 y guarda 2 en la misma variable."};
    }
    return scr_generar_hackeo("fundamentos");
}

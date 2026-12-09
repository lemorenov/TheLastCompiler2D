/// Estado de sesion. No equivale a un archivo de guardado.
function tlc_init() {
    tlc_perfil_init();
    if (!variable_global_exists("tlc_iniciado")) {
        global.tlc_iniciado = true;
        tlc_super_reset();
    tlc_perfil_aplicar();
        randomize();
        global.azar_hack_iniciado = true;
        global.estado_puertas = {};
        global.estado_contenedores = {};
        global.llaves = {};
        global.hack_bolsa = {};
        global.hack_ultimo = -1;
        global.ui_owner = noone;
        global.interaccion_objetivo = noone;
        global.entrada_usada = false;
        global.input_locked = false;
        global.pausa = false;
        global.terminal_portatil_abierta = false;
        global.popup_objeto_activo = false;
        global.menu = "juego";
        global.mapa_actual = undefined;
        global.mapa_cache = {};
    }
}

function tlc_nueva_partida() {
    tlc_init();
    tlc_super_reset();
    tlc_perfil_aplicar();
    global.estado_puertas = {};
    global.estado_contenedores = {};
    global.llaves = {};
    global.cines_sesion = {};   // v1.1: cinematicas vistas en esta partida (sobrevive a cargar)
    global.hack_bolsa = {};
    global.hack_ultimo = -1;
    global.hack_registro = [];
    global.ui_owner = noone;
    global.interaccion_objetivo = noone;
    global.terminal_portatil_abierta = false;
    global.popup_objeto_activo = false;
    global.pausa = false;
    global.menu = "juego";
    global.entrada_usada = true;
    global.input_locked = true;
    room_goto(rm_prologo);
}

/// Para contenido colocado, la clave deriva del room/tipo/posicion inicial.
/// Al crear contenido definitivo fijar id_persistente ANTES de Create.
function tlc_clave(_inst) {
    if (variable_instance_exists(_inst, "id_persistente")) {
        if (_inst.id_persistente != "") return _inst.id_persistente;
    }
    return room_get_name(room) + ":" + object_get_name(_inst.object_index)
        + ":" + string(_inst.xstart) + ":" + string(_inst.ystart);
}

function tlc_puerta_init(_tipo) {
    tlc_init();
    tipo_puerta = _tipo;
    id_puerta = tlc_clave(id);
    rango_interaccion = 24;
    jugador_cerca = false;
    terminal_abierta = false;
    pantalla_hack = 0;
    opcion_hack = 0;
    mensaje_hack = "";
    aviso_frames = 0;
    // Las puertas del mapa v2 llegan con llave_req antes de Create (llaves con simbolo).
    llave_necesaria = (variable_instance_exists(id, "llave_req") && llave_req != "") ? llave_req : "llave_archivo";
    if (!variable_struct_exists(global.estado_puertas, id_puerta)) {
        var _r = { desbloqueada: _tipo == "normal", abierta: false };
        if (_tipo == "electronica") {
            // Oficinas de profesores: su materia (llave_req = "tema_bd"...). Resto: una materia del piso.
            // El reto se elige una vez y se guarda con la puerta: no cambia en toda la partida.
            // 0.73: si el semestre elegido no llega a esa materia, sale otra del piso que si cubra.
            var _tema=(variable_instance_exists(id,"llave_req") && string_pos("tema_",llave_req)==1)?string_delete(llave_req,1,5):"";
            _tema=tlc_hack_elegir_tema(_tema,room_get_name(room));
            _r.reto=scr_generar_hackeo(_tema);
        }
        variable_struct_set(global.estado_puertas, id_puerta, _r);
    }
    registro_puerta = variable_struct_get(global.estado_puertas, id_puerta);
    bloqueada = !registro_puerta.desbloqueada;
    abierta = registro_puerta.abierta && !bloqueada;
    if (_tipo == "electronica") {
        reto_hack = registro_puerta.reto;
        pregunta_hack = reto_hack.pregunta;
        opciones_hack = reto_hack.opciones;
    }
    // 0.78: sprite propio por tipo. v1.1: la mascara cubre solo el hueco del muro (2 x 1 baldosas, filas 24-39);
    // la de spr_puerta_alan invadia 14 px el pasillo y la sala, y cerrada cortaba el paso junto al muro.
    mask_index = spr_puerta_h_mascara;
    sprite_index = _tipo=="electronica" ? spr_tlc_puerta_electronica : (_tipo=="llave" ? spr_tlc_puerta_llave : spr_tlc_puerta_normal);
    // v1.1: puerta en un muro vertical (mapa fiel al plano): la hoja se ve de canto y tapa un hueco de 1 x 2 baldosas.
    if (variable_instance_exists(id, "vertical") && vertical) {
        mask_index = spr_puerta_v_mascara;
        sprite_index = _tipo=="electronica" ? spr_tlc_puerta_v_electronica : (_tipo=="llave" ? spr_tlc_puerta_v_llave : spr_tlc_puerta_v_normal);
    }
    image_speed = 0;
    tlc_puerta_imagen();
    depth = -y;
}
/// 0: cerrada con cerrojo (electronica en rojo, llave con pasador); 1: cerrada sin cerrojo; 2: abierta (solo el marco).
function tlc_puerta_imagen() {
    image_alpha = 1;
    image_index = abierta ? 2 : (bloqueada ? 0 : 1);
}

function tlc_puerta_sync() {
    registro_puerta.desbloqueada = !bloqueada;
    registro_puerta.abierta = abierta;
    tlc_puerta_imagen();
}

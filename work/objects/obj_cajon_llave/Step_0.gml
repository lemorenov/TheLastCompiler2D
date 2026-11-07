jugador_cerca = global.interaccion_objetivo == id;
if (global.pausa || global.menu != "juego" || global.popup_objeto_activo) exit;
if (terminal_abierta) { tlc_hack_step(); exit; }
if (saqueado || !tlc_take(id, ord("E"))) exit;
if (!desbloqueado) {
    tlc_ui_open(id);
    pantalla_hack = 0;
    opcion_hack = 0;
    mensaje_hack = "";
} else {
    // 0.78: botin (municion, curas...) en archivadores y cajas fuertes. Si la mochila esta llena, se queda.
    if(!is_undefined(botin)) {
        if(!tlc_inv_add(botin.item,botin.n)){tlc_aviso("No te cabe: "+tlc_item_nombre(botin.item)+" x"+string(botin.n)+". Libera espacio.");exit;}
        saqueado = true;registro_contenedor.saqueado = true;
        if(botin.caja)image_index = 1;
        tlc_sonido("recoger");tlc_aviso((botin.caja?"Caja fuerte: ":"Cajon: ")+tlc_item_nombre(botin.item)+" x"+string(botin.n)+".");
        exit;
    }
    saqueado = true;
    registro_contenedor.saqueado = true;
    // Cajones tutoriales: linterna y cuchillo se presentan como hallazgo importante.
    if (llave_contenida == "linterna" || llave_contenida == "cuchillo") {
        if (llave_contenida == "linterna") { global.super.linterna = true; global.super.luz = true; }
        else { global.super.cuchillo = true; global.super.arma = "cuchillo"; }
        tlc_sonido("recoger");
        tlc_f2_present(llave_contenida);
        exit;
    }
    variable_struct_set(global.llaves, llave_contenida, true);
    var _popup = instance_find(obj_popup_objeto, 0);
    if (_popup == noone) _popup = instance_create_depth(0, 0, -15000, obj_popup_objeto);
    _popup.nombre_objeto = "Llave del archivo";
    _popup.descripcion_objeto = "Permite abrir la puerta del sector de archivos.";
    _popup.sprite_objeto = spr_llave_archivo;
    global.popup_objeto_activo = true;
    global.input_locked = true;
}

tlc_init();
id_contenedor = tlc_clave(id);
// Contenido configurable desde el mapa (linterna, cuchillo o llave); por defecto, la llave del archivo.
llave_contenida = variable_instance_exists(id, "contenido") ? contenido : "llave_archivo";
// 0.78: "cajon:balas:16" (archivador con municion) o "caja:balas_magnum:6" (caja fuerte). Piden un hackeo del banco.
botin = tlc_botin(llave_contenida);
if(!is_undefined(botin) && botin.caja){sprite_index = spr_tlc_caja_fuerte;mask_index = spr_archivador_alan;image_speed = 0;}
rango_interaccion = 24;
jugador_cerca = false;
mensaje_frames = 0;
terminal_abierta = false;
pantalla_hack = 0;
opcion_hack = 0;
mensaje_hack = "";
if (!variable_struct_exists(global.estado_contenedores, id_contenedor)) {
    variable_struct_set(global.estado_contenedores, id_contenedor,
        { saqueado: false, desbloqueado: false, reto: tlc_reto_cajon(llave_contenida) });
}
registro_contenedor = variable_struct_get(global.estado_contenedores, id_contenedor);
saqueado = registro_contenedor.saqueado;
if(!is_undefined(botin) && botin.caja)image_index = saqueado ? 1 : 0;
desbloqueado = registro_contenedor.desbloqueado;
reto_hack = registro_contenedor.reto;
depth = -y;

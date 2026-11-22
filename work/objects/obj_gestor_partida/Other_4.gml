tlc_combate_fx_reset();
tlc_mapa_cargar();
tlc_miedo_sala();   // 0.84: sustos pendientes cancelados y un respiro al entrar
// Room Start: no conservar referencias a instancias destruidas.
global.ui_owner = noone;
global.interaccion_objetivo = noone;
global.terminal_portatil_abierta = false;
global.popup_objeto_activo = false;
global.pausa = false;
global.input_locked = true;
if (room == rm_inicio) {
    global.menu = logos_vistos ? "titulo" : "logo_asi";
    logo_frames = 0;
    menu_indice = 0;
} else global.menu = "juego";

global.panel="";global.oculto=false;global.escondite=noone;global.cambio_room=false;
global.recarga=0;global.trazo=0;global.agarre=undefined;   // v1.1: un agarre no sigue en otra sala
tlc_world_spawn();
tlc_f2_spawn();
tlc_mapa_spawn();
var _alan=instance_find(obj_alan,0);
if(instance_exists(_alan) && !is_undefined(global.destino)) {
    _alan.x=global.destino.x;_alan.y=global.destino.y;
    with(_alan) { if(place_meeting(x,y,obj_pared)) { if(tlc_mapa_activo()){x=xstart;y=ystart;} else {x=80;y=272;} } }
}
global.destino=undefined;
// v1.1: las salas seguras (320 x 176) son más pequeñas que la vista de 384 x 216: la cámara deja de seguir a Alan
// y centra la sala en la pantalla, en vez de pegarla arriba a la izquierda con una franja negra.
tlc_camara_centrar_sala_pequena();
if(room!=rm_inicio)global.objetivo_reloj=300;
// Margen al entrar: un enemigo guardado junto a la puerta no golpea antes de reaccionar.
if(instance_exists(_alan))global.invulnerable=45;

if(room==rm_prologo)tlc_prologo_iniciar();

if(room==rm_infraestructura)tlc_aviso(variable_struct_exists(global.llaves,"tarjeta_p3")?"Tarjeta recuperada. El lector de la escalera permite entrar a P3.":"P4: hackea el acceso y recupera la tarjeta del ala este.");

if(room==rm_datos)tlc_aviso(variable_struct_exists(global.llaves,"fusible_p2")?"Fusible recuperado. Usa el acceso P2 de las escaleras.":"P3: el fusible fue trasladado a hemeroteca. Llave: almacen de mantenimiento P4.");

if(room==rm_laboratorio)tlc_aviso("P2: busca enfermeria y cuarentena para recuperar el pase.");
if(room==rm_recepcion)tlc_aviso("P1: guarda en el refugio. La llave del parqueadero esta en vigilancia.");

if(room==rm_final)tlc_epilogo_iniciar();
if(room==rm_parqueadero)tlc_aviso("Preparate junto a la entrada. Llama a Leo desde el marcador amarillo.");

if(room==rm_p5 && !tlc_llave("p5_intro")){variable_struct_set(global.llaves,"p5_intro",true);tlc_aviso("15:09. Todo esta a oscuras. Revisa los cajones de tu oficina (E): cada uno pide un diagnostico.");}
if(room==rm_p4 && !tlc_llave("p4_intro")){variable_struct_set(global.llaves,"p4_intro",true);tlc_aviso("P4 / Infraestructura. La tarjeta de mantenimiento esta en el cuarto electrico 407. Sala segura: 418, pasillo de servicio (oeste).");}
if(room==rm_p3 && !tlc_llave("p3_intro")){variable_struct_set(global.llaves,"p3_intro",true);tlc_aviso("P3 / Administracion y archivo. Aqui no hay sala segura. El fusible esta en la hemeroteca 306.");}
if(room==rm_p2 && !tlc_llave("p2_intro")){variable_struct_set(global.llaves,"p2_intro",true);tlc_aviso("P2 / I+D y servicio medico. Aqui empezo todo. Sala segura: consultorio 211, pasillo norte.");}
if(room==rm_p1 && !tlc_llave("p1_intro")){variable_struct_set(global.llaves,"p1_intro",true);tlc_aviso("P1 / Vestibulo. No hagas ruido cerca del comedor. El Primer Compilador esta en el centro del vestibulo.");}
if(room==rm_sotano && !tlc_llave("sot_intro")){variable_struct_set(global.llaves,"sot_intro",true);tlc_aviso("Sotano. El montacargas vuelve a tener energia. Garita S4: parqueadero B, junto al paso peatonal.");}
if(room==rm_direccion && !tlc_director_derrotado())tlc_aviso("El despacho del director. Alguien te observa desde el escritorio.");

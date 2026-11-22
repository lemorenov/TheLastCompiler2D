function tlc_f2_rooms() {return ["rm_oficina_alan", "rm_security", "rm_pasillo", "rm_escaleras", "rm_infraestructura", "rm_datos", "rm_laboratorio", "rm_recepcion", "rm_parqueadero", "rm_direccion", "rm_cafeteria", "rm_vestuarios", "rm_mantenimiento", "rm_almacen", "rm_hemeroteca", "rm_reuniones", "rm_enfermeria", "rm_cuarentena", "rm_pruebas", "rm_vigilancia"];}
function tlc_f2_labels() {return ["Oficina P5", "Security P5", "Pasillo P5", "Escaleras", "Infraestructura P4", "Datos P3", "Laboratorio P2", "Recepcion P1", "Parqueadero", "Direccion", "Cafeteria", "Vestuarios", "Mantenimiento", "Almacen", "Hemeroteca", "Sala de reuniones", "Enfermeria", "Cuarentena", "Sala de pruebas", "Vigilancia"];}
function tlc_f2_room_index(_name) { var _r=tlc_f2_rooms();for(var _i=0;_i<array_length(_r);_i++)if(_r[_i]==_name)return _i;return -1;}
function tlc_f2_extra(_name) {return tlc_f2_room_index(_name)>=10;}
function tlc_f2_edges() {return [["rm_pasillo", "rm_cafeteria", 80, 80, ""], ["rm_cafeteria", "rm_vestuarios", 560, 288, "llave_vestuarios"], ["rm_infraestructura", "rm_mantenimiento", 240, 80, ""], ["rm_mantenimiento", "rm_almacen", 560, 288, "llave_almacen"], ["rm_datos", "rm_hemeroteca", 560, 80, "llave_hemeroteca"], ["rm_oficina_alan", "rm_reuniones", 560, 272, ""], ["rm_laboratorio", "rm_enfermeria", 560, 80, ""], ["rm_enfermeria", "rm_cuarentena", 560, 288, "llave_cuarentena"], ["rm_cuarentena", "rm_pruebas", 560, 288, "llave_pruebas"], ["rm_recepcion", "rm_vigilancia", 560, 80, "llave_vigilancia"]];}
function tlc_f2_momos() {return [[64, 208], [144, 272], [560, 112], [112, 112], [592, 304], [240, 240], [592, 112], [592, 304], [336, 176], [560, 288], [592, 112], [464, 112], [416, 288], [592, 256], [560, 112], [128, 112], [560, 160], [224, 272], [560, 240], [560, 112]];}
function tlc_f2_keys() {return [["rm_cafeteria", "llave_vestuarios", 560, 176, "Llave de vestuarios"], ["rm_mantenimiento", "llave_almacen", 480, 176, "Llave del almacen"], ["rm_almacen", "llave_hemeroteca", 592, 80, "Llave de hemeroteca"], ["rm_enfermeria", "llave_cuarentena", 352, 272, "Llave de cuarentena"], ["rm_cuarentena", "llave_pruebas", 560, 176, "Llave de pruebas"], ["rm_p5", "llave_vigilancia", 1912, 392, "Llave de vigilancia"]];}
function tlc_f2_secrets() {return [["rm_p5", 136, 536, "BATTLE CITY", "Dos tanques, un aguila y una promesa: proteger lo que importa.\n\nUna foto del primer juego de Alan. Detras dice: expediente 1/6."], ["rm_p4", 1944, 552, "HELLO WORLD", "El primer programa de la empresa solo saludaba. El ultimo aprendio a responder.\n\nEntre repuestos: expediente 2/6."], ["rm_p3", 1912, 392, "EL ULTIMO COMPILADOR", "Compilar no significa que todo este bien. Las pruebas comenzaron despues del despliegue.\n\nRecorte archivado: expediente 3/6."], ["rm_p5", 520, 184, "LEO Y EL CAFE", "Leo dejo un ranking de cafes y una nota: si sobrevivimos a esta entrega, invito yo.\n\nBajo la taza: expediente 4/6."], ["rm_p2", 1704, 72, "PROYECTO R.P.D.", "Un prototipo de uniforme inspirado en los juegos favoritos de Alan. Seis expedientes abren el vestuario digital.\n\nInforme clasificado: expediente 5/6."], ["rm_p1", 1672, 536, "SIETE MINUTOS", "El director escribio: siete minutos deberian bastar. Nadie supo para que.\n\nUltima grabacion: expediente 6/6."]];}

function tlc_f2_key_name(_key) {
 var _k=tlc_f2_keys();for(var _i=0;_i<array_length(_k);_i++)if(_k[_i][1]==_key)return _k[_i][4];
 switch(_key){case "fusible_p2":return "Fusible de emergencia";case "pase_recepcion":return "Pase de recepcion";case "tarjeta_p3":return "Tarjeta de mantenimiento";case "llave_parqueadero":return "Llave del parqueadero";
 case "llave_archivo":return "Llave del archivo";case "llave_punto_coma":return "Llave ;";case "llave_bloque":return "Llave { }";case "llave_numeral":return "Llave #";
 case "modulo_red":return "Modulo de nucleo RED";case "modulo_datos":return "Modulo de nucleo DATOS";case "modulo_logica":return "Modulo de nucleo LOGICA";
 case "monumento_activado":return "el Primer Compilador (faltan modulos)";
 case "libro_hackeos":return "Compendio de los profesores";
 case "llaves_auto":return "Llaves de tu carro";case "credencial_leo":return "Credencial de Leo";}
 return tlc_item_nombre(_key);
}
function tlc_f2_key_hint(_key) {
 switch(_key) {
 case "llave_vestuarios":return "Abre los vestuarios desde la cafeteria de P5.";
 case "llave_almacen":return "Abre el almacen al fondo de mantenimiento, P4.";
 case "llave_hemeroteca":return "Abre la hemeroteca 306 de P3, en su pasillo norte. Alli esta el fusible.";
 case "llave_cuarentena":return "Abre la unidad de cuarentena 215 de P2, bajo la galeria del atrio. Alli esta el pase.";
 case "llave_pruebas":return "Abre la sala de pruebas desde cuarentena. Acceso opcional.";
 case "llave_vigilancia":return "Abre vigilancia desde el ala este de recepcion, P1.";
 case "fusible_p2":return "Instalalo en el acceso P2 de las escaleras de servicio.";
 case "pase_recepcion":return "Permite bajar a recepcion desde el laboratorio.";
 case "llave_parqueadero":return "Abre la salida al parqueadero desde recepcion.";
 case "modulo_red":case "modulo_datos":case "modulo_logica":return "Encaja en una de las tres ranuras del Primer Compilador, en el atrio de P1. Hacen falta los tres.";
 case "llave_numeral":return "Abre las puertas marcadas con #: almacen 404 de P4 y contabilidad 314 de P3, entre otras.";
 case "llave_punto_coma":return "Abre las puertas marcadas con ;: reuniones Lovelace 511 de P5 y vestuarios 409 de P4.";
 case "llave_bloque":return "Abre las puertas marcadas con { }: direccion 521 de P5 y sala de juntas 312 de P3.";
 case "linterna":return "F: encender o apagar. Apunta con el raton. La luz revela lo oculto... y algunos infectados la siguen.";
 case "cuchillo":return "Clic izquierdo: ataque cuerpo a cuerpo. Hace poco ruido; no sirve contra grupos.";
 case "linterna_plus":return "Linterna tactica: el haz llega mas lejos y revela mejor lo oculto.";
 case "tarjeta_p3":return "Activa el lector P3 en las escaleras de servicio.";
 case "libro_hackeos":return "Catorce profesores, una solucion para cada cerradura. Al hackear, la respuesta aparece en la terminal.";
 case "llaves_auto":return "Se las prestaste a Leo esta manana. Abren tu carro, en la plaza 17 del sotano.";
 case "credencial_leo":return "La credencial de Leo en LabGit. En la foto del primer dia, los dos sonrien.";
 }
 return "Equipo disponible. Q o 1-6: seleccionar arma. R: recargar.";
}
function tlc_f2_present(_item) {
 global.f2_item=_item;global.panel="hallazgo";global.input_locked=true;global.entrada_usada=true;
}
function tlc_f2_important(_item) {
 return string_pos("llave_",_item)==1 || _item=="tarjeta_p3" || _item=="fusible_p2" || _item=="pase_recepcion"
 || string_pos("modulo_",_item)==1 || _item=="linterna_plus" || _item=="libro_hackeos" || _item=="llaves_auto" || _item=="credencial_leo" || _item=="pistola" || _item=="escopeta" || _item=="mp5" || _item=="magnum" || _item=="linterna";
}
function tlc_f2_spawn() {
 var _here=room_get_name(room),_e=tlc_f2_edges();
 for(var _i=0;_i<array_length(_e);_i++) {
  var _v=_e[_i];
  if(_here==_v[0]) {
   var _o=tlc_spawn_element("f2_puerta_"+string(_i),"salida",_v[2],_v[3],tlc_f2_labels()[tlc_f2_room_index(_v[1])],"",1,_v[1],64,272);
   _o.requiere=_v[4];
  }
  if(_here==_v[1])tlc_spawn_element("f2_retorno_"+string(_i),"salida",48,304,"Volver a "+tlc_f2_labels()[tlc_f2_room_index(_v[0])],"",1,_v[0],_v[2],_v[3]+16);
 }
 var _k=tlc_f2_keys();
 for(var _i=0;_i<array_length(_k);_i++)if(_here==_k[_i][0])tlc_spawn_element("f2_"+_k[_i][1],"pickup",_k[_i][2],_k[_i][3],_k[_i][4],_k[_i][1]);
 var _s=tlc_f2_secrets();
 for(var _i=0;_i<array_length(_s);_i++)if(_here==_s[_i][0])tlc_spawn_element("f2_secreto_"+string(_i),"secreto",_s[_i][1],_s[_i][2],"Inspeccionar recuerdo oculto");
 if(room==rm_hemeroteca)tlc_spawn_element("p3_fusible","pickup",560,288,"Recoger fusible de emergencia","fusible_p2");
 if(room==rm_cuarentena)tlc_spawn_element("p2_pase","pickup",400,272,"Recoger pase de recepcion","pase_recepcion");
 if(room==rm_vigilancia)tlc_spawn_element("p1_llave","pickup",560,176,"Recoger llave del parqueadero","llave_parqueadero");
 if(room==rm_vestuarios)tlc_spawn_element("f2_cura_vest","pickup",352,272,"Vendas x2","cura",2);
 if(room==rm_almacen)tlc_spawn_element("f2_balas_alm","pickup",192,112,"Municion x16","balas",16);
 if(room==rm_enfermeria)tlc_spawn_element("f2_botiquin","pickup",240,176,"Botiquin","botiquin");
 if(room==rm_pruebas)tlc_spawn_element("f2_mag_ammo","pickup",464,288,"Municion Magnum x6","balas_magnum",6);
 // Unlockable return loops: only accessible after opening them from the far side.
 if(room==rm_vestuarios) {var _o=tlc_spawn_element("f2_atajo_vest","salida",96,272,"Desatrancar atajo a Security","",1,"rm_security",176,272);_o.atajo="atajo_vestuarios";}
 if(room==rm_security) {var _o=tlc_spawn_element("f2_atajo_sec","salida",176,288,"Atajo a vestuarios","",1,"rm_vestuarios",96,256);_o.requiere="atajo_vestuarios";}
 if(room==rm_vigilancia) {var _o=tlc_spawn_element("f2_atajo_vig","salida",96,272,"Desatrancar atajo a enfermeria","",1,"rm_enfermeria",96,272);_o.atajo="atajo_vigilancia";}
 if(room==rm_enfermeria) {var _o=tlc_spawn_element("f2_atajo_enf","salida",96,288,"Atajo a vigilancia","",1,"rm_vigilancia",96,256);_o.requiere="atajo_vigilancia";}
 // Every new sector has one manageable encounter; cafeteria/reuniones provide breathing room.
 if(room==rm_mantenimiento)tlc_spawn_enemy("f2_tecnico",560,240,416,144);
 if(room==rm_almacen)tlc_spawn_enemy("f2_almacen",336,272,336,80);
 if(room==rm_hemeroteca)tlc_spawn_enemy("f2_archivero",560,176,304,272);
 if(room==rm_cuarentena)tlc_spawn_enemy("f2_paciente",352,240,560,176);
 if(room==rm_pruebas)tlc_spawn_enemy("f2_prueba",400,112,464,288);
 if(room==rm_vigilancia)tlc_spawn_enemy("f2_guardia",560,256,352,144);
}
function tlc_f2_secret(_clave) {
 var _s=tlc_f2_secrets();
 for(var _i=0;_i<array_length(_s);_i++)if(_clave=="f2_secreto_"+string(_i)) {
  variable_struct_set(global.recogidos,_clave,true);variable_struct_set(global.llaves,"leida_"+_clave,true);global.nota_titulo=_s[_i][3];global.nota_texto=_s[_i][4];
  var _n=0;for(var _j=0;_j<6;_j++)if(variable_struct_exists(global.recogidos,"f2_secreto_"+string(_j)) && variable_struct_get(global.recogidos,"f2_secreto_"+string(_j)))_n++;
  global.nota_texto+="\n\nExpedientes encontrados: "+string(_n)+" / 6.";
  if(_n==6 && !global.perfil.rpd){global.perfil.rpd=true;global.perfil_pendiente=true;tlc_perfil_guardar();global.nota_texto+="\nUniforme RPD desbloqueado. Seleccionalo en Extras.";}
  global.nota_clave=_clave;tlc_doc_abrir();global.panel="nota";global.input_locked=true;return;
 }
}
function tlc_f2_hidden_visible(_o) {
 var _a=instance_find(obj_alan,0);if(!instance_exists(_a))return false;
 var _dist=point_distance(_a.x,_a.y,_o.x,_o.y);
 if(!tlc_linea_libre(_a.x,_a.y,_o.x,_o.y))return false;
 if(_dist<=22)return true;
 if(_dist>110 || !global.super.linterna || !global.super.luz || global.oculto)return false;
 if(global.super.dificultad==3 && global.super.bateria<=0)return false;
 return abs(angle_difference(point_direction(_a.x,_a.y-8,mouse_x,mouse_y),point_direction(_a.x,_a.y-8,_o.x,_o.y)))<22;
}
function tlc_f2_sprite(_prefix,_facing) {return asset_get_index("spr_"+_prefix+"_"+_facing);}
function tlc_f2_weapon(_a) {
 if(global.oculto || global.muerto)return;
 var _arma=global.super.arma;
 if(!variable_struct_exists(global.super,_arma) || !variable_struct_get(global.super,_arma))return;
 var _spr=asset_get_index("spr_f2_"+_arma);if(_spr<0)return;
 var _ang=point_direction(_a.x,_a.y-10,mouse_x,mouse_y);
 var _recoil=global.trazo>0?2:0;
 var _px=_a.x+lengthdir_x(6-_recoil,_ang),_py=_a.y-10+lengthdir_y(6-_recoil,_ang);
 var _sy=cos(degtorad(_ang))<0?-0.65:0.65;
 if(global.recarga>0)_ang+=18;
 draw_sprite_ext(_spr,0,_px,_py,0.65,_sy,_ang,c_white,_a.image_alpha);
}
function tlc_f2_alan_draw(_a) {
 var _back=mouse_y<_a.y-10;
 // 0.75: Alan v2 empuna el arma como en los run and gun clasicos: el cuerpo camina y la parte de arriba
 // sostiene el arma con una pose dibujada por direccion (spr_alan2_<traje>_<arma>, generado por generar_armas.py).
 if(tlc_alan2_activo() && tlc_alan2_armado_visible(_a)) {
  var _d8=variable_instance_exists(_a,"aim_dir8")?_a.aim_dir8:6;
  var _b=tlc_alan2_arma_base(_d8),_paso=_a.walk_moving?floor(_a.walk_phase) mod 4:1;
  var _bob=(_paso mod 2==1)?-1:0,_anim=tlc_alan2_arma_anim();
  var _spr=tlc_alan2_sprite(global.perfil.traje,global.super.arma);
  var _x=round(_a.x),_y=round(_a.y);
  draw_sprite_ext(_spr,15+_b.base*3+_anim,_x,_y+_bob,_b.xs,1,0,c_white,_a.image_alpha);
  draw_sprite_ext(tlc_alan2_sprite(global.perfil.traje,"armado"),tlc_alan2_dir(tlc_alan2_cara(_d8))*4+_paso,_x,_y,1,1,0,c_white,_a.image_alpha);
  draw_sprite_ext(_spr,_b.base*3+_anim,_x,_y+_bob,_b.xs,1,0,c_white,_a.image_alpha);
  return;
 }
 if(_back)tlc_f2_weapon(_a);
 tlc_unarmed_draw(_a.x,_a.y,_a.facing,_a.walk_phase,_a.walk_moving,global.perfil.traje,_a.image_alpha,1);
 if(!_back)tlc_f2_weapon(_a);
}

function tlc_f2_enemy_draw(_e) {
 var _dir="down",_ang=_e.mirada;
 if(_ang>=45 && _ang<135)_dir="up";else if(_ang>=135 && _ang<225)_dir="left";else if(_ang>=225 && _ang<315)_dir="down";else _dir="right";
 var _prefix=_e.object_index==obj_leo_jefe?"mutante":(_e.object_index==obj_director?"director":"infectado");
 var _spr=tlc_f2_sprite(_prefix,_dir);
 if(_spr<0){draw_sprite_ext(_e.sprite_index,_e.image_index,_e.x,_e.y,1,1,0,_e.image_blend,1);return;}
 // v1.1: el que se prepara para atacar tiembla; el aturdido se tambalea. Piel: los que siguen la luz, palidos y
 // azulados; los que cazan por el oido, amarillentos (sin iconos sobre la cabeza).
 var _ox=0,_col=c_white;
 if(_e.object_index==obj_infectado) {
  if(_e.golpe>0)_ox=choose(-1,1);
  else if(_e.aturdido>0)_ox=round(sin(current_time/90)*1.5);
  if(_e.sentido=="luz")_col=make_color_rgb(196,208,226);
  else if(_e.sentido=="oido")_col=make_color_rgb(228,206,166);
 }
 draw_sprite_ext(_spr,_e.walk_moving?_e.walk_frame:1,_e.x+_ox,_e.y,1,1,0,_col,1);
}

function tlc_f2_blood() {
 var _index=tlc_f2_room_index(room_get_name(room));if(_index<0)return;
 var _sprs=[spr_f2_sangre_charco,spr_f2_sangre_gotas,spr_f2_sangre_rastro,spr_f2_sangre_mano];
 // Deterministic positions: stable on revisiting, no effect on AI random state.
 for(var _i=0;_i<12;_i++) {
  var _x=48+((_index*83+_i*137) mod 544),_y=64+((_index*29+_i*61) mod 240);
  if((room==rm_security || room==rm_recepcion) && _x<192)continue;
  if(collision_point(_x,_y,obj_pared,false,true)!=noone)continue;
  if(_i==3 && room!=rm_security && room!=rm_recepcion && room!=rm_reuniones && room!=rm_cafeteria)
      draw_sprite_ext(spr_f2_cadaver,0,_x,_y,0.6,0.6,0,c_white,0.9);
  var _sz=0.45+((_i+_index) mod 4)*0.15;
  draw_sprite_ext(_sprs[_i mod 4],0,_x,_y,_sz,_sz,(_i*37) mod 360,c_white,0.72);
 }
 draw_set_color(c_white);draw_set_alpha(1);
}
function tlc_f2_map_draw() {
 if(tlc_mapa_activo()){tlc_mapa_plano_draw();return;}
 var _r=tlc_f2_rooms(),_labels=tlc_f2_labels();
 draw_set_color(c_white);draw_text(40,70,"EMPRESA / 20 SECTORES   |   MOMO "+string(tlc_momo_total())+"/20");
 for(var _i=0;_i<20;_i++) {
  var _col=_i div 10,_row=_i mod 10,_x=40+_col*290,_y=99+_row*17;
  var _here=room_get_name(room)==_r[_i],_visited=variable_struct_exists(global.visitados,_r[_i]) && variable_struct_get(global.visitados,_r[_i]);
  draw_set_color(_here?c_lime:(_visited?c_white:c_gray));
  draw_text(_x,_y,(_here?"> ":"  ")+_labels[_i]);
  var _m=tlc_momo_sector(_r[_i]);draw_text(_x+238,_y,_visited?string(_m.recogidos)+"/1":"?");
 }
 draw_set_color(c_yellow);draw_text(40,274,tlc_objetivo().titulo);draw_set_color(c_white);
 draw_text_ext(40,294,tlc_mapa_pista(),14,548);
 draw_set_color(c_gray);draw_text(40,328,"Verde: aqui | Gris: sin explorar | J: pistas | M/ESC: cerrar");
}
function tlc_f2_present_draw() {
 draw_set_color(make_color_rgb(10,16,22));draw_rectangle(72,68,568,316,false);
 draw_set_color(make_color_rgb(205,170,100));draw_rectangle(76,72,564,312,true);
 draw_set_halign(fa_center);draw_text(320,88,"OBJETO IMPORTANTE OBTENIDO");
 var _it=global.f2_item,_sp=asset_get_index("spr_f2_"+_it);
 if(_sp<0)_sp=string_pos("llave",_it)>0?spr_f2_llave:spr_f2_tarjeta;
 if(_it=="linterna" || _it=="linterna_plus") {
  draw_set_color(make_color_rgb(70,82,90));draw_rectangle(286,146,330,166,false);
  draw_set_color(make_color_rgb(165,187,175));draw_rectangle(330,139,346,173,false);
  draw_set_color(c_white);draw_line(292,149,322,149);
 } else if(_it=="fusible_p2") {
  draw_set_color(make_color_rgb(127,196,193));draw_rectangle(292,146,348,166,false);
  draw_set_color(c_silver);draw_rectangle(284,142,296,170,false);draw_rectangle(344,142,356,170,false);
  draw_set_color(c_yellow);draw_line(297,156,343,156);
 } else draw_sprite_ext(_sp,0,320,158,3,3,0,c_white,1);
 draw_set_color(c_white);draw_text(320,206,tlc_f2_key_name(_it));
 draw_set_halign(fa_left);draw_text_ext(100,240,tlc_f2_key_hint(_it),17,440);
 draw_set_halign(fa_center);draw_set_color(c_gray);draw_text(320,290,"ENTER / ESC - Continuar");draw_set_halign(fa_left);draw_set_color(c_white);
}

// 0.51: phase is measured in travelled world pixels, never in Draw calls.
function tlc_walk_advance(_phase,_distance,_stride) {
    if(_distance<=0 || _distance>16 || _stride<=0)return _phase;
    return (_phase+_distance*4/_stride) mod 4;
}
function tlc_walk_step(_a,_stride,_active) {
    var _d=point_distance(_a.xprevious,_a.yprevious,_a.x,_a.y);
    _a.walk_moving=_active && _d>0.001 && _d<=16;
    if(_a.walk_moving)_a.walk_phase=tlc_walk_advance(_a.walk_phase,_d,_stride);
    // Rest on a passing pose, but retain the phase for the next movement.
    _a.walk_frame=_a.walk_moving?floor(_a.walk_phase):1;
    _a.image_speed=0;
    _a.image_index=_a.walk_frame;
}

// Modular upper body. The animation phase and collision mask remain on the legs.
function tlc_armed_config(_weapon) {
    switch(_weapon) {
        case "cuchillo":return {kind:"knife",gx:6,gy:12,sx:6,sy:12,scale:0.48,reach:6,recoil:0};
        case "pistola":return {kind:"pistol",gx:7,gy:11,sx:7,sy:11,scale:0.55,reach:6,recoil:1};
        case "magnum":return {kind:"brace",gx:7,gy:10,sx:7,sy:11,scale:0.57,reach:5,recoil:1.8};
        case "escopeta":return {kind:"long",gx:7,gy:12,sx:23,sy:11,scale:0.48,reach:3,recoil:1.5};
        case "mp5":return {kind:"long",gx:11,gy:10,sx:21,sy:6,scale:0.48,reach:3.5,recoil:0.7};
        case "ak":return {kind:"long",gx:9,gy:11,sx:23,sy:6,scale:0.48,reach:3,recoil:1};
    }
    return undefined;
}
/// Punto desde el que Alan apunta: el pecho (el origen del sprite esta en los pies).
function tlc_aim_pivot_y(_a) {return _a.y-12;}
/// 0.75: direccion de apuntado en 8 sectores (0 der, 1 diag. arriba-der, 2 arriba ... 6 abajo, 7 diag. abajo-der),
/// con 5 grados de histeresis para que no tiemble en los bordes. Decide la pose del arma y hacia donde mira Alan.
function tlc_aim_dir8_update(_a) {
    if(!variable_instance_exists(_a,"aim_dir8"))_a.aim_dir8=6;
    if(abs(angle_difference(_a.aim_angle,_a.aim_dir8*45))<=27.5)return;
    _a.aim_dir8=((round(_a.aim_angle/45) mod 8)+8) mod 8;
}
function tlc_alan2_cara(_d8) {
    switch(_d8){case 2:return "up";case 6:return "down";case 3:case 4:case 5:return "left";}
    return "right";
}
/// Pose del arma para un sector: base dibujada (0 der, 1 diag. arriba, 2 arriba, 3 abajo, 4 diag. abajo) y espejo.
function tlc_alan2_arma_base(_d8) {
    switch(_d8) {
        case 1:return {base:1,xs:1};case 2:return {base:2,xs:1};case 3:return {base:1,xs:-1};case 4:return {base:0,xs:-1};
        case 5:return {base:4,xs:-1};case 6:return {base:3,xs:1};case 7:return {base:4,xs:1};
    }
    return {base:0,xs:1};
}
function tlc_aim_update(_a) {
    // 0.74/0.75: medido desde el pecho, con una zona muerta de 12 px: con el cursor sobre Alan no gira.
    if(point_distance(_a.x,tlc_aim_pivot_y(_a),mouse_x,mouse_y)<12)return;
    _a.aim_angle=point_direction(_a.x,tlc_aim_pivot_y(_a),mouse_x,mouse_y);
    tlc_aim_dir8_update(_a);
    if(tlc_alan2_activo()){_a.aim_facing=tlc_alan2_cara(_a.aim_dir8);_a.aim_flip=_a.aim_facing=="left"?-1:1;return;}
    var _horizontal=cos(degtorad(_a.aim_angle));
    if(_horizontal>0.12)_a.aim_flip=1;
    else if(_horizontal< -0.12)_a.aim_flip=-1;
    var _centre=270;
    switch(_a.aim_facing){case "right":_centre=0;break;case "up":_centre=90;break;case "left":_centre=180;break;}
    // Eight degrees of hysteresis prevents head flickering at diagonal boundaries.
    if(abs(angle_difference(_a.aim_angle,_centre))<=53)return;
    var _ang=_a.aim_angle;
    if(_ang>=45 && _ang<135)_a.aim_facing="up";
    else if(_ang>=135 && _ang<225)_a.aim_facing="left";
    else if(_ang>=225 && _ang<315)_a.aim_facing="down";
    else _a.aim_facing="right";
}
function tlc_armed_point(_x,_y,_lx,_ly,_angle,_scale,_flip) {
    return {x:_x+lengthdir_x(_lx*_scale,_angle)+lengthdir_x(_ly*_scale*_flip,_angle-90),
            y:_y+lengthdir_y(_lx*_scale,_angle)+lengthdir_y(_ly*_scale*_flip,_angle-90)};
}
function tlc_armed_pose(_a,_weapon) {
    var _cfg=tlc_armed_config(_weapon);if(is_undefined(_cfg))return undefined;
    var _ang=_a.aim_angle,_reach=_cfg.reach;
    var _flip=_a.aim_flip;
    var _cx=round(_a.x),_cy=round(_a.y)-15;
    var _shot=global.combate_fx.disparo>0 && !global.combate_fx.cuchillo;
    if(_shot)_reach-=_cfg.recoil*min(1,global.combate_fx.disparo/3);
    if(_cfg.kind=="knife" && global.trazo>0 && global.combate_fx.cuchillo) {
        var _t=clamp(1-global.trazo/6,0,1);
        _ang+=-45+90*_t;_reach+=sin(_t*pi)*2;
    }
    var _reload=global.recarga>0 && _cfg.kind!="knife";
    var _reload_weight=0;
    if(_reload) {
        var _weapon_cfg=tlc_arma_config(_weapon);
        if(!is_undefined(_weapon_cfg))_reload_weight=clamp(min((_weapon_cfg.recarga-global.recarga)/6,global.recarga/6),0,1);
        _ang+=(_flip>0?-25:25)*_reload_weight;_reach=max(2,_reach-2*_reload_weight);
    }
    var _rh=tlc_armed_point(_cx,_cy,_reach,1.5,_ang,1,1);
    var _lh=tlc_armed_point(_rh.x,_rh.y,_cfg.sx-_cfg.gx,_cfg.sy-_cfg.gy,_ang,_cfg.scale,_flip);
    if(_cfg.kind=="brace")_lh=tlc_armed_point(_rh.x,_rh.y,-0.5,1.5,_ang,1,1);
    if(_cfg.kind=="knife" || _cfg.kind=="pistol") {
        var _free=tlc_armed_shoulders(_cx,_cy,_a.aim_facing).left;
        _lh={x:_free.x,y:_free.y+6};
    }
    if(_reload) {
        var _mag=tlc_armed_point(_rh.x,_rh.y,0,3,_ang,1,_flip);
        _lh.x=lerp(_lh.x,_mag.x,_reload_weight);_lh.y=lerp(_lh.y,_mag.y,_reload_weight);
    }
    var _s=tlc_armed_shoulders(_cx,_cy,_a.aim_facing);
    var _ls=_s.left,_rs=_s.right;
    // Move the complete grip assembly inward if a diagonal pose exceeds arm reach.
    // Both hands move together, so long-gun foregrips remain exactly attached.
    for(var _j=0;_j<4;_j++) {
        var _dl=point_distance(_ls.x,_ls.y,_lh.x,_lh.y);
        if(_dl>10.5) {
            var _lx=(_ls.x-_lh.x)*(1-10.5/_dl),_ly=(_ls.y-_lh.y)*(1-10.5/_dl);
            _lh.x+=_lx;_lh.y+=_ly;_rh.x+=_lx;_rh.y+=_ly;
        }
        var _dr=point_distance(_rs.x,_rs.y,_rh.x,_rh.y);
        if(_dr>10.5) {
            var _rx=(_rs.x-_rh.x)*(1-10.5/_dr),_ry=(_rs.y-_rh.y)*(1-10.5/_dr);
            _lh.x+=_rx;_lh.y+=_ry;_rh.x+=_rx;_rh.y+=_ry;
        }
    }
    // Weapon origin is (4,8); bind its actual grip pixel to the right hand.
    var _origin=tlc_armed_point(_rh.x,_rh.y,4-_cfg.gx,8-_cfg.gy,_ang,_cfg.scale,_flip);
    return {cfg:_cfg,angle:_ang,flip:_flip,right:_rh,left:_lh,rs:_rs,ls:_ls,origin:_origin,reload:_reload};
}
function tlc_armed_elbow(_shoulder,_hand,_bend,_scale=1) {
    var _d=max(0.001,point_distance(_shoulder.x,_shoulder.y,_hand.x,_hand.y));
    var _l=max(3.5*_scale,min(6*_scale,(_d+_scale)/2)),_dir=point_direction(_shoulder.x,_shoulder.y,_hand.x,_hand.y);
    var _angle=_dir+_bend*radtodeg(arccos(clamp(_d/(2*_l),-1,1)));
    return {x:_shoulder.x+lengthdir_x(_l,_angle),y:_shoulder.y+lengthdir_y(_l,_angle)};
}
function tlc_armed_arm(_shoulder,_hand,_left,_outfit,_scale=1) {
    var _elbow=tlc_armed_elbow(_shoulder,_hand,_left?1:-1,_scale);
    var _sleeve=_outfit=="rpd"?make_color_rgb(28,40,61):make_color_rgb(29,30,32);
    var _skin=make_color_rgb(223,155,106),_dark=make_color_rgb(12,15,20);
    draw_set_color(_dark);draw_line_width(_shoulder.x,_shoulder.y,_elbow.x,_elbow.y,4*_scale);
    draw_line_width(_elbow.x,_elbow.y,_hand.x,_hand.y,3*_scale);
    draw_set_color(_sleeve);draw_line_width(_shoulder.x,_shoulder.y,_elbow.x,_elbow.y,2.5*_scale);
    draw_set_color(_outfit=="elegante"?_sleeve:_skin);
    draw_line_width(_elbow.x,_elbow.y,_hand.x,_hand.y,2*_scale);
    if(_outfit=="elegante") {
        draw_set_color(make_color_rgb(218,220,217));
        draw_line_width(lerp(_elbow.x,_hand.x,0.8),lerp(_elbow.y,_hand.y,0.8),_hand.x,_hand.y,2*_scale);
    }
    if(_outfit=="original" && _left) {
        // Tattoo stays on the anatomical left arm; it never swaps when aiming.
        draw_set_color(_dark);
        draw_line_width(lerp(_elbow.x,_hand.x,0.2),lerp(_elbow.y,_hand.y,0.2),lerp(_elbow.x,_hand.x,0.6),lerp(_elbow.y,_hand.y,0.6),1*_scale);
    }
}
function tlc_armed_hands(_p,_outfit,_scale=1) {
    draw_set_color(_outfit=="rpd"?make_color_rgb(17,23,31):make_color_rgb(230,165,117));
    draw_circle(round(_p.right.x),round(_p.right.y),1.1*_scale,false);
    draw_circle(round(_p.left.x),round(_p.left.y),1.1*_scale,false);
}
function tlc_armed_draw(_a) {
    if(global.oculto || global.muerto)return false;
    var _weapon=global.super.arma;
    if(!variable_struct_exists(global.super,_weapon) || !variable_struct_get(global.super,_weapon))return false;
    var _p=tlc_armed_pose(_a,_weapon);if(is_undefined(_p))return false;
    var _outfit=global.perfil.traje;
    var _core=asset_get_index("spr_core_"+_outfit+"_"+_a.aim_facing);
    var _gun=asset_get_index("spr_f2_"+_weapon);if(_core<0 || _gun<0)return false;
    var _legs=tlc_leg_sprite(_outfit,_a.facing,_a.walk_moving),_frame=_a.walk_moving?_a.walk_frame:0;
    if(_legs<0)return false;
    var _alpha=draw_get_alpha(),_colour=draw_get_color();draw_set_alpha(_a.image_alpha);
    // Complete, arm-free legs keep hips and knees intact in every frame.
    draw_sprite_ext(_legs,_frame,round(_a.x),round(_a.y),1,1,0,c_white,_a.image_alpha);
    var _back=_a.aim_facing=="up",_left_far=_p.ls.y<_p.rs.y;
    if(_back || _left_far)tlc_armed_arm(_p.ls,_p.left,true,_outfit);
    if(_back || !_left_far)tlc_armed_arm(_p.rs,_p.right,false,_outfit);
    if(_back) {
        draw_sprite_ext(_gun,0,_p.origin.x,_p.origin.y,_p.cfg.scale,_p.cfg.scale*_p.flip,_p.angle,c_white,_a.image_alpha);
        tlc_armed_hands(_p,_outfit);
    }
    draw_sprite_ext(_core,0,round(_a.x),round(_a.y)-11,1,1,0,c_white,_a.image_alpha);
    if(!_back) {
        if(_left_far)tlc_armed_arm(_p.rs,_p.right,false,_outfit);
        else tlc_armed_arm(_p.ls,_p.left,true,_outfit);
        draw_sprite_ext(_gun,0,_p.origin.x,_p.origin.y,_p.cfg.scale,_p.cfg.scale*_p.flip,_p.angle,c_white,_a.image_alpha);
        tlc_armed_hands(_p,_outfit);
    }
    draw_set_alpha(_alpha);draw_set_color(_colour);return true;
}

// Falloff uses physical distance, not the shortened length of a ray hitting a wall.
function tlc_light_falloff(_distance,_alcance=208) {
    return max(0,1-power(clamp(_distance/_alcance,0,1),3));
}
// Full lower-body resources replace the seven-pixel crop used in 0.52.
function tlc_leg_sprite(_outfit,_direction,_moving) {
    return asset_get_index("spr_legs_"+_outfit+(_moving?"_walk_":"_idle_")+_direction);
}
// One skeleton for both unarmed and armed Alan: no design swap at equip time.
// Provisional 0.57: complete frames from 0.50. No assembled limbs.
// ------------------------------------------------------------------------------------------
// Alan v2 (0.70): sprites spr_alan2_<traje>_<walk|idle|armado>, 16 fotogramas (direccion * 4 + paso).
// Generados por tools/generar_alan.py con la cabeza de los provisionales. Extras > V vuelve a los clasicos.
// ------------------------------------------------------------------------------------------
function tlc_alan2_activo() {
    return !variable_global_exists("perfil") || !variable_struct_exists(global.perfil,"alan_v2") || global.perfil.alan_v2;
}
function tlc_alan2_dir(_d) {
    switch(_d){case "up":return 1;case "left":return 2;case "right":return 3;}
    return 0;
}
function tlc_alan2_sprite(_outfit,_estado) {return asset_get_index("spr_alan2_"+_outfit+"_"+_estado);}
/// Respiracion en reposo: inspira durante 0,9 s de cada 2,4 s.
function tlc_alan2_respira() {return (current_time mod 2400)<900?1:0;}
function tlc_alan2_armado_visible(_a) {
    if(global.oculto || global.muerto)return false;
    var _arma=global.super.arma;
    if(_arma=="ninguna")return false;   // 0.75: sin arma, Alan camina con las manos libres
    if(!variable_struct_exists(global.super,_arma) || !variable_struct_get(global.super,_arma))return false;
    return tlc_alan2_sprite(global.perfil.traje,_arma)>=0 && tlc_alan2_sprite(global.perfil.traje,"armado")>=0;
}
/// Fotograma de la pose: 0 reposo, 1 disparo (o preparar el tajo), 2 retroceso (o el tajo).
function tlc_alan2_arma_anim() {
    var _fx=global.combate_fx;
    if(global.super.arma=="cuchillo") {
        var _t=variable_struct_exists(_fx,"tajo")?_fx.tajo:0;
        return _t>6?1:(_t>0?2:0);
    }
    var _r=variable_struct_exists(_fx,"retroceso")?_fx.retroceso:0;
    return _r>3?1:(_r>0?2:0);
}
/// Punto del arma en el mundo (boca del canon o salida de casquillos), segun la pose actual.
function tlc_alan2_arma_punto(_a,_tipo) {
    var _d8=variable_instance_exists(_a,"aim_dir8")?_a.aim_dir8:6;
    var _b=tlc_alan2_arma_base(_d8),_p=tlc_arma_v2_punto(global.super.arma,_b.base,_tipo);
    var _paso=_a.walk_moving?floor(_a.walk_phase) mod 4:1;
    return {x:round(_a.x)+_p[0]*_b.xs,y:round(_a.y)+((_paso mod 2==1)?-1:0)+_p[1],
        angulo:_b.xs>0?tlc_arma_v2_angulo(_b.base):180-tlc_arma_v2_angulo(_b.base)};
}
/// Brazos hacia el arma: el de atras al mango; el de delante al guardamanos (armas largas) o tambien al mango.
/// Mismo calculo de posicion que tlc_f2_weapon, para que las manos coincidan con el arma.
function tlc_alan2_brazos(_a,_dir) {
    var _arma=global.super.arma,_ang=point_direction(_a.x,_a.y-10,mouse_x,mouse_y);
    var _recoil=global.trazo>0?2:0;
    var _mx=_a.x+lengthdir_x(6-_recoil,_ang),_my=_a.y-10+lengthdir_y(6-_recoil,_ang);
    var _largo=_arma=="escopeta" || _arma=="mp5" || _arma=="ak";
    var _sx=_mx+lengthdir_x(_largo?8:1,_ang+(global.recarga>0?18:0)),_sy=_my+lengthdir_y(_largo?8:1,_ang+(global.recarga>0?18:0));
    var _y=_a.y-13,_h1,_h2;
    if(_dir=="left" || _dir=="right") {_h1={x:_a.x,y:_y};_h2={x:_a.x-1,y:_y};}
    else {
        // De frente o de espaldas: el hombro del lado contrario al canon sujeta el mango.
        var _lado=cos(degtorad(_ang))>=0?1:-1;
        _h1={x:_a.x-6*_lado,y:_y};_h2={x:_a.x+5*_lado,y:_y};
    }
    var _t=global.perfil.traje;
    var _manga=_t=="elegante"?make_color_rgb(44,43,43):(_t=="rpd"?make_color_rgb(30,38,66):make_color_rgb(26,25,27));
    // Manga corta solo en el traje original; el R.P.D. lleva manga larga y guantes negros (0.71).
    var _corta=_t=="original",_piel=_t=="rpd"?make_color_rgb(26,26,30):make_color_rgb(251,189,136);
    draw_set_alpha(_a.image_alpha);
    tlc_alan2_brazo(_h1.x,_h1.y,_mx,_my,_manga,_piel,_corta);
    if(_arma!="cuchillo")tlc_alan2_brazo(_h2.x,_h2.y,_sx,_sy,_manga,_piel,_corta);
    tlc_f2_weapon(_a);
    draw_set_color(_piel);
    draw_rectangle(round(_mx)-1,round(_my)-1,round(_mx),round(_my),false);
    if(_arma!="cuchillo")draw_rectangle(round(_sx)-1,round(_sy)-1,round(_sx),round(_sy),false);
    draw_set_alpha(1);draw_set_color(c_white);
}
function tlc_alan2_brazo(_x0,_y0,_x1,_y1,_manga,_piel,_corta) {
    draw_set_color(c_black);draw_line_width(_x0,_y0,_x1,_y1,4);
    var _mx=_corta?lerp(_x0,_x1,0.35):_x1,_my=_corta?lerp(_y0,_y1,0.35):_y1;
    draw_set_color(_manga);draw_line_width(_x0,_y0,_mx,_my,2);
    if(_corta){draw_set_color(_piel);draw_line_width(_mx,_my,_x1,_y1,2);}
}
/// Alan quieto para cinematicas y prologo (v2 si esta activo; si no, el sprite clasico).
function tlc_alan_pose(_dir,_x,_y,_esc,_ang=0) {
    var _s=tlc_alan2_activo()?tlc_alan2_sprite(variable_global_exists("perfil")?global.perfil.traje:"original","idle"):-1;
    if(_s>=0){draw_sprite_ext(_s,tlc_alan2_dir(_dir)*4+tlc_alan2_respira(),_x,_y,_esc,_esc,_ang,c_white,1);return;}
    draw_sprite_ext(asset_get_index("spr_alan_idle_"+_dir),0,_x,_y,_esc,_esc,_ang,c_white,1);
}
function tlc_unarmed_draw(_x,_y,_direction,_phase,_moving,_outfit,_alpha,_scale) {
 if(tlc_alan2_activo()) {
  var _s2=tlc_alan2_sprite(_outfit,_moving?"walk":"idle");
  if(_s2>=0) {
   draw_sprite_ext(_s2,tlc_alan2_dir(_direction)*4+(_moving?floor(_phase) mod 4:tlc_alan2_respira()),round(_x),round(_y),_scale,_scale,0,c_white,_alpha);
   return true;
  }
 }
 var _prefix=_outfit=="original"?(_moving?"alan_walk":"alan_idle"):_outfit;
 var _spr=tlc_f2_sprite(_prefix,_direction);
 if(_spr<0)return false;
 var _frame=_moving?floor(_phase) mod 4:(_outfit=="original"?0:1);
 draw_sprite_ext(_spr,_frame,round(_x),round(_y),_scale,_scale,0,c_white,_alpha);
 return true;
}

function tlc_armed_shoulders(_x,_y,_direction,_scale=1) {
    // Anatomical left arm carries the tattoo in all four views.
    if(_direction=="up")return {left:{x:_x-3*_scale,y:_y},right:{x:_x+3*_scale,y:_y}};
    if(_direction=="left")return {left:{x:_x,y:_y+1*_scale},right:{x:_x-1*_scale,y:_y-1*_scale}};
    if(_direction=="right")return {left:{x:_x+1*_scale,y:_y-1*_scale},right:{x:_x,y:_y+1*_scale}};
    return {left:{x:_x+3*_scale,y:_y},right:{x:_x-3*_scale,y:_y}};
}

// Visual muzzle/blade tip in the same transformed sprite coordinates as the weapon.
// Kept public for existing combat effects; matches the provisional weapon transform.
function tlc_armed_tip(_a) {
 if(tlc_alan2_activo() && tlc_alan2_armado_visible(_a))return tlc_alan2_arma_punto(_a,"boca");
 var _ang=point_direction(_a.x,_a.y-10,mouse_x,mouse_y);
 var _recoil=global.trazo>0?2:0;
 var _x=_a.x+lengthdir_x(6-_recoil,_ang),_y=_a.y-10+lengthdir_y(6-_recoil,_ang);
 var _sy=cos(degtorad(_ang))<0?-0.65:0.65;
 if(global.recarga>0)_ang+=18;
 var _tx=30,_ty=8;
 switch(global.super.arma) {
 case "cuchillo":_tx=30;_ty=11;break;
 case "pistola":_tx=26;_ty=5;break;
 case "magnum":_tx=29;_ty=4;break;
 case "mp5":_tx=28;_ty=5;break;
 case "ak":_tx=30;_ty=6;break;
 }
 return tlc_armed_point(_x,_y,_tx-4,_ty-8,_ang,0.65,_sy/0.65);
}

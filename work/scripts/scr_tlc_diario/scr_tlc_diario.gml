// Derived from campaign facts: never writes progression or a second save state.
function tlc_etapa() {
    if(tlc_llave("campana_completada"))return 7;
    if(tlc_leo_derrotado())return 6;
    if(tlc_llave("monumento_activado") || tlc_llave("llave_parqueadero"))return 5;
    if(tlc_llave("pase_recepcion"))return 4;
    if(tlc_llave("llave_estudio"))return 3;   // v1.1: el fusible ya es parte del Piso 2
    if(tlc_llave("tarjeta_p3"))return 2;
    if(variable_struct_exists(global.visitados,"rm_piso2") && global.visitados.rm_piso2)return 1;
    return 0;
}
function tlc_objetivo() {
    var _etapa=tlc_etapa();
    var _titulos=["Encuentra las escaleras de emergencia","Recupera la tarjeta de mantenimiento","Busca la llave de la zona de estudio","Busca el pase de recepcion","Activa el Primer Compilador","Encuentra a Leo","Regresa al carro","De vuelta con Sofia"];
    var _destinos=["rm_piso2","rm_piso2","rm_piso1","rm_piso1","rm_lobby","rm_sotano","rm_sotano","rm_final"];
    var _pistas=["Revisa los cajones de tu oficina: linterna, cuchillo y llave del archivo. Guarda en el cuarto de seguridad (oficina D) y baja por las escaleras de emergencia del ala oeste.","En el Piso 2, el taller da la llave del almacen, el almacen la del archivo y el archivo el fusible. Con el fusible, el cuadro electrico da energia a la reja de la jaula de racks: alli estan la tarjeta y el modulo DATOS.","En el Piso 1, el ultimo ticket de la mesa de ayuda dice donde esta la llave de la zona de estudio: en la sala de QA y pruebas (hackeo), junto a las escaleras.","El pase esta en el cubiculo 5 de la zona de estudio (norte del Piso 1). El modulo LOGICA, en el open space del oeste. Con el pase, baja al lobby por las escaleras de emergencia.","Encaja los tres modulos (RED del Piso 3, DATOS del Piso 2, LOGICA del Piso 1) en el monumento del atrio del lobby. Vigilancia 109 muestra los que faltan.","Baja por el acceso de mantenimiento del monumento. Guarda en la garita (junto a la rampa de ingreso) y busca a Leo en el carril norte.","Recoge las llaves que Leo dejo caer. Tu carro esta en la plaza 17, en la fila norte del parqueadero.","La ruta principal ha terminado. Puedes volver a jugar desde el titulo."];
    return {etapa:_etapa,titulo:_titulos[_etapa],destino:_destinos[_etapa],pista:_pistas[_etapa]};
}
function tlc_ruta_objetivo(_destino) {
    var _actual=room_get_name(room);
    if(_actual==_destino)return "Estas en el sector del objetivo.";
    switch(_actual) {
        case "rm_piso3":
            if(!global.super.linterna || !global.super.cuchillo)return "Revisa los tres cajones de tu oficina 501 (E). Cada uno pide un diagnostico distinto.";
            return "Guardado y baul: cuarto de seguridad (oficina D, al este de la plaza). Escaleras de emergencia: ala oeste.";
        case "rm_piso3_segura":return "Las escaleras de emergencia estan en el ala oeste: cruza el pasillo central.";
        case "rm_piso2":
            if(!tlc_llave("llave_numeral"))return "Taller de mantenimiento (oeste, junto a las escaleras): la llave # abre el almacen.";
            if(!tlc_llave("llave_hemeroteca"))return "Almacen (este, junto a la cafeteria del nucleo): ahi esta la llave del archivo general.";
            if(!tlc_llave("fusible_p2"))return "Archivo general (norte): el fusible de emergencia esta al fondo, entre las estanterias.";
            if(!tlc_llave("energia_servidores"))return "Cuadro electrico (pasillo de mantenimiento, ala oeste): pon el fusible para dar energia a la jaula de racks.";
            if(!tlc_llave("tarjeta_p3"))return "Jaula de racks (sala tecnica, bajo los ascensores): el modulo DATOS y la tarjeta de mantenimiento.";
            return "Con la tarjeta, baja por las escaleras de emergencia del ala oeste.";
        case "rm_piso1_segura":return "Las escaleras de emergencia del Piso 1 estan en el ala oeste: cruza la cafeteria y el pasillo central.";
        case "rm_lobby":
            if(tlc_llave("monumento_activado"))return "El acceso de mantenimiento esta abierto en la base del monumento. Bajalo para llegar al sotano.";
            if(tlc_monumento_faltan()!="")return "Faltan modulos: "+tlc_monumento_faltan()+". Las camaras de Vigilancia (este del atrio) los muestran.";
            return "Examina El Primer Compilador, en el centro del atrio.";
        case "rm_sotano":
            if(tlc_leo_derrotado())return "Tu carro esta en la plaza 17, en la fila norte del parqueadero.";
            return "Sal de la sala tecnica al parqueadero. La garita (sala segura) esta junto a la rampa de ingreso; Leo, en el carril norte.";
        case "rm_sotano_segura":return "Sal al parqueadero. Leo te espera en el carril norte, junto a tu carro (plaza 17).";
        case "rm_piso2_segura":return "Las escaleras de emergencia estan en el ala oeste: cruza el pasillo central.";
        case "rm_piso1":
            if(!tlc_llave("llave_estudio"))return "Mesa de ayuda (centro): el ultimo ticket. La llave de la zona de estudio esta en la sala de QA (oeste, hackeo).";
            if(!tlc_llave("pase_recepcion"))return "Zona de estudio (norte de los ascensores): el pase esta en el cubiculo 5.";
            if(!tlc_llave("modulo_logica"))return "Open space (oeste): el modulo LOGICA. Despues, baja al lobby por las escaleras de emergencia.";
            return "Con el pase, baja al lobby por las escaleras de emergencia del ala oeste.";
        case "rm_direccion":return "El despacho es opcional. La puerta doble del recibidor vuelve a la antesala de direccion del Piso 3.";
    }
    return "Consulta el plano con M durante la exploracion.";
}
function tlc_diario_input() {
    if(global.panel!="diario")return false;
    global.input_locked=true;global.entrada_usada=true;
    if(keyboard_check_pressed(vk_escape) || keyboard_check_pressed(ord("J")) || keyboard_check_pressed(ord("H")) || tlc_raton_atras()) {
        global.panel="";return true;
    }
    // Ratón (v1.1): clic en una pestaña (x = 26 + i * 118, y = 68).
    if(tlc_raton_clic())for(var _t=0;_t<5;_t++)if(tlc_raton_en(22+_t*118,64,136+_t*118,86)){global.diario_pagina=_t;global.diario_nota=0;return true;}
    if(keyboard_check_pressed(vk_right)){global.diario_pagina=min(4,global.diario_pagina+1);global.diario_nota=0;}
    if(keyboard_check_pressed(vk_left))global.diario_pagina=max(0,global.diario_pagina-1);
    if(global.diario_pagina==4) {
        var _notas=tlc_notas_leidas();
        if(keyboard_check_pressed(vk_down))global.diario_nota=min(max(0,array_length(_notas)-1),global.diario_nota+1);
        if(keyboard_check_pressed(vk_up))global.diario_nota=max(0,global.diario_nota-1);
        // v1.1: la rueda cambia de nota; un clic sobre la nota la abre.
        global.diario_nota=clamp(global.diario_nota+tlc_raton_rueda(),0,max(0,array_length(_notas)-1));
        // 0.83: ENTER abre la nota como documento; al cerrarla se vuelve al diario.
        if((keyboard_check_pressed(vk_enter) || tlc_raton_boton(16,96,624,300)) && array_length(_notas)>0) {
            tlc_nota_texto(_notas[min(global.diario_nota,array_length(_notas)-1)]);
            tlc_doc_abrir();global.nota_volver="diario";global.panel="nota";return true;
        }
    }
    return true;
}
function tlc_objetivo_hud() {
    if(global.panel!="" || global.ui_owner!=noone || global.muerto || global.popup_objeto_activo || global.oculto)return;
    if((room==rm_sotano && tlc_llave("combate_leo") && !tlc_leo_derrotado())
       || (room==rm_direccion && tlc_llave("combate_director") && !tlc_director_derrotado()))return;
    if(!variable_global_exists("objetivo_reloj") || global.objetivo_reloj<=0)return;
    var _o=tlc_objetivo(),_a=min(1,global.objetivo_reloj/60)*min(1,(361-global.objetivo_reloj)/30);
    draw_set_halign(fa_left);draw_set_valign(fa_top);
    draw_set_alpha(0.8*_a);draw_set_color(make_color_rgb(150,190,175));draw_text_transformed(14,30,"OBJETIVO",0.7,0.7,0);
    draw_set_color(make_color_rgb(225,222,205));draw_text(14,42,_o.titulo);
    draw_set_alpha(1);draw_set_color(c_white);
}
function tlc_diario_draw() {
    draw_set_halign(fa_left);draw_set_valign(fa_top);draw_set_alpha(0.98);
    draw_set_color(make_color_rgb(8,18,20));draw_rectangle(16,56,624,332,false);draw_set_alpha(1);
    var _tabs=["OBJETIVO","PROGRESO","CONTROLES","SUPERVIVENCIA","NOTAS"];
    for(var _i=0;_i<5;_i++) {
        draw_set_color(_i==global.diario_pagina?make_color_rgb(119,222,179):c_gray);
        draw_text(26+_i*118,68,_tabs[_i]);
    }
    draw_set_color(c_white);var _o=tlc_objetivo();
    switch(global.diario_pagina) {
        case 0:
            draw_set_color(c_lime);draw_text(32,102,_o.titulo);draw_set_color(c_white);
            draw_text_ext(32,131,_o.pista,17,566);
            draw_set_color(c_yellow);draw_text(32,183,"DESDE TU UBICACION");draw_set_color(c_white);
            draw_text_ext(32,207,tlc_ruta_objetivo(_o.destino),17,566);
            draw_set_color(c_gray);draw_text(32,261,"Guardar es manual: salas seguras: el cuarto de seguridad de cada piso y la garita del parqueadero.");
            draw_text(32,281,"El diario pausa la accion; abrir un hackeo no la pausa.");break;
        case 1:
            var _hitos=["Llegar a las escaleras de emergencia","Conseguir la tarjeta (Piso 2)","Conseguir la llave de estudio (Piso 1)","Conseguir el pase (Piso 1)","Activar el Primer Compilador","Resolver encuentro con Leo","Alcanzar el carro"];
            for(var _i=0;_i<7;_i++) {
                draw_set_color(_i<_o.etapa?c_lime:(_i==_o.etapa?c_white:c_gray));
                draw_text(32,102+_i*21,_i<_o.etapa?"[OK] "+_hitos[_i]:(_i==_o.etapa?"> "+_hitos[_i]:"--- Paso pendiente por descubrir ---"));
            }
            draw_set_color(c_white);draw_text(32,257,"Momo "+string(tlc_momo_total())+"/20 | Secretos "+string(tlc_mapa_secretos_total())+"/"+string(tlc_mapa_secretos_max())+" | Profesores "+string(tlc_profesores_leidos())+"/14 | Expedientes "+string(tlc_expedientes_total())+"/6");
            draw_text(32,280,"Director (opcional): "+(tlc_director_derrotado()?"derrotado":"pendiente")+" | Armadura: "+(tlc_armadura_activa()?"activa":"pendiente"));break;
        case 2:
            var _controles=["WASD: moverse | Shift: sigilo | Espacio: correr (hace ruido)","Mouse: apuntar linterna y ataque | F: encender/apagar luz","Clic: atacar | R: recargar | Agarrado: E, Espacio o clic sin parar","Q: cambiar arma | 0: guardar el arma | 1 cuchillo, 2 pistola, 3 escopeta, 5 Magnum","E: interactuar / entrar o salir de un escondite","I: inventario (Q/E pestanas: objetos, archivos, mapa) | O: ordenar","M: mapa (pestana del inventario) | J: diario | H: esta ayuda","ESC o clic derecho: cerrar interfaz | ESC: pausar | En pausa, A: audio"];
            for(var _i=0;_i<8;_i++)draw_text(32,104+_i*24,_controles[_i]);break;
        case 4:
            var _notas=tlc_notas_leidas();
            if(array_length(_notas)==0) {
                draw_text(32,110,"Aun no has archivado notas.");
                draw_text(32,142,"Lee documentos con E durante la exploracion.");
            } else {
                var _indice=min(global.diario_nota,array_length(_notas)-1);
                tlc_nota_texto(_notas[_indice]);
                draw_text(32,99,string(_indice+1)+"/"+string(array_length(_notas))+" | Arriba/abajo o rueda: cambiar nota | ENTER o clic: leer");
                draw_set_color(c_yellow);draw_text(32,122,global.nota_titulo);draw_set_color(c_white);
                draw_text_ext(32,148,global.nota_texto,16,566);
            }
            break;
        case 3:
            var _consejos=["Piel gris: ve de frente. Palidos y azulados: siguen el haz de la linterna.","Amarillentos: casi ciegos, pero oyen de lejos; Espacio (correr) los atrae.","Shift evita ruido de pasos, pero no te vuelve invisible.","Rompe la linea de vision antes de usar un escondite.","Hackeos: 1-3 seleccion/orden; escribe en terminal; Enter valida.","Primer error: ruido. Errores repetidos: alarma. ESC permite salir.","Los refugios permiten guardar. Descansar no genera recursos.","Si tiembla, va a lanzarse. Si te agarra: E, Espacio o clic sin parar."];
            for(var _i=0;_i<8;_i++)draw_text(32,104+_i*24,_consejos[_i]);break;
    }
    draw_set_color(make_color_rgb(119,222,179));draw_text(32,309,"Izq. / der. o clic en la pestana: pagina | J / H / ESC o clic derecho: cerrar");
    draw_set_color(c_white);draw_set_alpha(1);
}

// One source of truth shared with the journal; map reads never advance progress.
function tlc_mapa_estado(_sector) {
    var _aqui=room_get_name(room)==_sector;
    var _objetivo=tlc_objetivo().destino==_sector;
    if(_aqui && _objetivo)return "AQUI / OBJETIVO";
    if(_aqui)return "ESTAS AQUI";
    if(_objetivo)return "OBJETIVO";
    return variable_struct_exists(global.visitados,_sector) && variable_struct_get(global.visitados,_sector)?"Visitado":"Sin explorar";
}
function tlc_mapa_pista() {
    var _o=tlc_objetivo();
    return room_get_name(room)==_o.destino?_o.pista:tlc_ruta_objetivo(_o.destino);
}

/// Zonas exploradas del mapa v2 (las que pintan el plano), sin contar salas seguras ni secretas.
function tlc_zonas_exploradas() {
    var _salas=tlc_mapa_salas(),_vistas=0,_total=0;
    for(var _i=0;_i<array_length(_salas);_i++) {
        var _d=tlc_mapa_get(_salas[_i]);
        if(is_undefined(_d) || _d.segura)continue;
        for(var _j=0;_j<array_length(_d.zonas);_j++) {
            var _z=_d.zonas[_j];
            if(_z[7]!="" || _z[6]=="pasillo")continue;
            _total++;
            if(variable_struct_exists(global.zonas_vistas,_salas[_i]+":"+_z[4]))_vistas++;
        }
    }
    return [_vistas,_total];
}
function tlc_expedientes_total() {
    var _n=0;
    for(var _j=0;_j<6;_j++)if(variable_struct_exists(global.recogidos,"f2_secreto_"+string(_j)) && variable_struct_get(global.recogidos,"f2_secreto_"+string(_j)))_n++;
    return _n;
}
/// v1.1: tiempo de juego (fotogramas) como H:MM:SS.
function tlc_tiempo_texto(_f) {
    var _s=floor(_f/max(1,game_get_speed(gamespeed_fps))),_h=floor(_s/3600),_m=floor(_s/60)%60,_r=_s%60;
    return string(_h)+":"+(_m<10?"0":"")+string(_m)+":"+(_r<10?"0":"")+string(_r);
}
/// v1.1: los hackeos de la partida, contados desde el estado guardado de puertas y cajones: resueltos sin ayuda (menos
/// de dos fallos, antes de que aparezcan las pistas), con pistas y con el kit de puenteo. [total, sin_ayuda, pistas, kit]
function tlc_rango_hackeos() {
    var _r=[0,0,0,0],_fuentes=[global.estado_puertas,global.estado_contenedores],_ok=["desbloqueada","desbloqueado"];
    for(var _f=0;_f<2;_f++) {
        var _s=_fuentes[_f];if(!is_struct(_s))continue;
        var _k=variable_struct_get_names(_s);
        for(var _i=0;_i<array_length(_k);_i++) {
            var _e=variable_struct_get(_s,_k[_i]);
            if(!is_struct(_e) || !variable_struct_exists(_e,_ok[_f]) || !variable_struct_get(_e,_ok[_f]))continue;
            if(!variable_struct_exists(_e,"reto") || !is_struct(_e.reto))continue;
            _r[0]++;
            if(variable_struct_exists(_e.reto,"puenteada") && _e.reto.puenteada)_r[3]++;
            else if(variable_struct_exists(_e.reto,"intentos") && _e.reto.intentos>=2)_r[2]++;
            else _r[1]++;
        }
    }
    return _r;
}
/// v1.1: rango del final (100 puntos): hackeos 40 (sin ayuda entero, con pistas la mitad, con kit nada), tiempo 25,
/// guardados 15 y coleccion 20 (secretas, expedientes, Momo y profesores). A desde 80, B desde 60, C desde 40; si no, D.
function tlc_rango() {
    var _h=tlc_rango_hackeos(),_seg=global.super.tiempo/max(1,game_get_speed(gamespeed_fps)),_g=global.super.guardados;
    var _ph=_h[0]>0?round(40*(_h[1]+0.5*_h[2])/_h[0]):0;
    var _pt=_seg<3600?25:(_seg<5400?15:(_seg<7200?8:0));
    var _pg=_g<=5?15:(_g<=10?8:0);
    var _col=(tlc_mapa_secretos_total()/max(1,tlc_mapa_secretos_max())+tlc_expedientes_total()/6+tlc_momo_total()/20+tlc_profesores_leidos()/14)/4;
    var _pc=round(20*_col),_tot=_ph+_pt+_pg+_pc;
    var _letra=_tot>=80?"A":(_tot>=60?"B":(_tot>=40?"C":"D"));
    var _titulos={A:"Ingeniero de sistemas",B:"Desarrollador senior",C:"Practicante",D:"Sobreviviente"};
    return {hackeos:_h,hack:_ph,tiempo:_pt,guardados:_pg,coleccion:_pc,total:_tot,letra:_letra,titulo:variable_struct_get(_titulos,_letra)};
}
/// Guarda en el perfil el mejor rango (por puntos). Devuelve true si es un record.
function tlc_rango_registrar(_r) {
    tlc_perfil_init();
    if(_r.total<=global.perfil.mejor_puntos)return false;
    global.perfil.mejor_puntos=_r.total;global.perfil.mejor_rango=_r.letra;
    if(!tlc_perfil_guardar())global.perfil_pendiente=true;
    return true;
}
/// Filas del resumen del final: [etiqueta, valor].
function tlc_resumen_final() {
    var _dificultades=["Facil","Normal","Dificil","Profesional"],_z=tlc_zonas_exploradas(),_h=tlc_rango_hackeos();
    return [
        ["Dificultad",_dificultades[global.super.dificultad]+"   |   Semestre "+string(tlc_hack_semestre())],
        ["Tiempo de juego",tlc_tiempo_texto(global.super.tiempo)],
        ["Guardados",string(global.super.guardados)+" veces"],
        ["Hackeos",string(_h[0])+" resueltos: "+string(_h[1])+" sin ayuda, "+string(_h[2])+" con pistas, "+string(_h[3])+" con kit"],
        ["Exploracion","salas "+string(_z[0])+"/"+string(_z[1])+" | secretas "+string(tlc_mapa_secretos_total())+"/"+string(tlc_mapa_secretos_max())+" | expedientes "+string(tlc_expedientes_total())+"/6"],
        ["Coleccion","Momo "+string(tlc_momo_total())+"/20 | profesores "+string(tlc_profesores_leidos())+"/14"],
        ["Director",(tlc_director_derrotado()?"derrotado":"sin enfrentar")+" | recuerdo de Leo: "+(tlc_llave("credencial_leo")?"recogido":"no recogido")]
    ];
}

function tlc_nota_texto(_clave) {
        global.nota_clave=_clave;   // 0.83: soporte del documento (tlc_doc_meta)
        if(_clave=="leo_credencial"){global.nota_titulo="CREDENCIAL DE LEO";global.nota_texto="LabGit / Desarrollo de software. Leo - piso 3, despacho 502.\n\nPegada detras, una foto del primer dia: Leo y Alan delante del Primer Compilador, con dos cafes. Escrito a mano: 'Socio, el de manana lo pagas tu.'";return;}
        if(_clave=="p4_cinta_0001"){global.nota_titulo="CINTA 0001 / PRIMER COMPILADOR";global.nota_texto="La primera copia de seguridad de LabGit, de cuando el Primer Compilador era una sola maquina en un garaje.\n\nEtiqueta a mano: Si alguna vez todo falla, empezad de nuevo desde aqui. El primer programa no saludaba al mundo: aprendia de el.";return;}
        if(_clave=="dir_contrato"){global.nota_titulo="CONTRATO / PROYECTO COMPILA";global.nota_texto="Entre LabGit y un cliente sin nombre. Objeto: adaptar los modelos del Primer Compilador al tejido vivo.\n\nClausula 14: en caso de contencion fallida, direccion sellara el edificio desde dentro. Firmado: German Augusto Osorio.";return;}
        // 0.64: notas de los catorce profesores invitados a la jornada (cada una guarda un fragmento de la clave).
        if(_clave=="prof_villegas"){global.nota_titulo="PROF. EDUARDO JOSE VILLEGAS / ALGORITMOS";global.nota_texto="Me encerre en el auditorio despues de la charla de la manana; nadie alcanzo a hacer preguntas. Si lees esto, piensa como un algoritmo: divide el problema, resuelve las partes y no repitas trabajo. Las cerraduras de LabGit premian a quien piensa antes de teclear.\n\nLos catorce profesores invitados a la jornada dejamos un compendio con la solucion de cada cerradura en la sala de profesores, detras de la sala de exposiciones del lobby. Cada uno guardo un fragmento de la clave.\n\nFragmento 1/14 de la clave: C";return;}
        if(_clave=="prof_bermon"){global.nota_titulo="PROF. LEONARDO BERMON / ING. DE SOFTWARE";global.nota_texto="La reunion de requisitos termino en gritos y luego en silencio. Nadie documento el brote; nadie documenta nada nunca. Un tal Leo, de la 502, decia en el cafe que su mejor amigo era el unico que escribia pruebas.\n\nLas cerraduras de este piso preguntan por procesos, patrones y pruebas. Lee el enunciado completo, como un requisito: lo que no esta escrito no existe.\n\nFragmento 2/14 de la clave: O";return;}
        if(_clave=="prof_duque"){global.nota_titulo="PROF. NESTOR DARIO DUQUE / MINERIA DE DATOS";global.nota_texto="Los registros de acceso cuentan la historia mejor que nadie. Agrupe los incidentes por sala y todos los caminos llevan a I+D, tres dias antes de la evacuacion. Los datos no mienten; solo hay que limpiarlos primero.\n\nSi una cerradura te pide una metrica, escribe la formula en un papel antes de responder. Precision no es lo mismo que exhaustividad.\n\nFragmento 3/14 de la clave: M";return;}
        if(_clave=="prof_morozco"){global.nota_titulo="PROF. MAURICIO OROZCO / ESTRUCTURAS DE DATOS";global.nota_texto="Organizamos a los sobrevivientes como una cola: el primero que llego fue el primero en salir por las escaleras de emergencia. Funciono hasta que alguien se colo.\n\nSi una cerradura te pide recorrer un arbol o evaluar una pila, dibuja la estructura. La memoria engana cuando hay miedo. Yo me quedo a cerrar la puerta.\n\nFragmento 4/14 de la clave: P";return;}
        if(_clave=="prof_uribe"){global.nota_titulo="PROF. ANA LORENA URIBE / SISTEMAS OPERATIVOS";global.nota_texto="El control de accesos sigue vivo: cada puerta es un proceso bloqueado que espera una senal. Mate todos los procesos que pude, pero el sistema se reinicia solo cada pocos minutos.\n\nSi una cerradura te pide un comando, piensa en Linux: casi todo es un archivo. Y no corras nada como root si no sabes lo que hace.\n\nFragmento 5/14 de la clave: I";return;}
        if(_clave=="prof_tabares"){global.nota_titulo="PROF. VALENTINA TABARES / BASES DE DATOS";global.nota_texto="Consulte la base de empleados antes de que cayera la red. SELECT nombre FROM empleados WHERE estado = 'evacuado' devolvio muy pocas filas.\n\nLas cerraduras de administracion aceptan consultas completas: escribe las palabras clave y los nombres de tablas y columnas tal como te los dan. Y recuerda que un UPDATE sin WHERE cambia la tabla entera.\n\nFragmento 6/14 de la clave: L";return;}
        if(_clave=="prof_zapata"){global.nota_titulo="PROF. CARLOS ANDRES ZAPATA / VIDEOJUEGOS";global.nota_texto="La recreativa todavia funciona. Me quede mirando el GAME OVER mas tiempo del que admitiria en clase. Esto se parece demasiado a un survival horror: recursos escasos, puertas con acertijos, salas seguras y monstruos que oyen tus pasos.\n\nSi sales, ya sabes como se disena la tension: cada sonido es una mecanica. Camina despacio.\n\nFragmento 7/14 de la clave: A";return;}
        if(_clave=="prof_cardona"){global.nota_titulo="PROF. LUZ STELLA CARDONA / GESTION DE PROYECTOS";global.nota_texto="Riesgo registrado hace un mes: 'contencion del laboratorio de I+D'. Probabilidad baja, impacto alto, respuesta: aceptar. Nadie lo escalo.\n\nHice un cronograma de evacuacion con su ruta critica: las escaleras de emergencia son la unica actividad sin holgura. No te desvies de ella sin una buena razon.\n\nFragmento 8/14 de la clave: _";return;}
        if(_clave=="prof_valencia"){global.nota_titulo="PROF. FRANCISCO JAVIER VALENCIA / AUDITORIA";global.nota_texto="Los registros muestran que alguien con credenciales de administrador desactivo los controles del biobanco a las 6:12 a. m. Segregacion de funciones: inexistente. El dinero salia en efectivo, en el coche del director, desde su garaje privado del sotano.\n\nLas cerraduras de este piso evaluan controles. Desconfia de la respuesta comoda.\n\nFragmento 9/14 de la clave: Y";return;}
        if(_clave=="prof_aristizabal"){global.nota_titulo="PROF. LUZ ANGELA ARISTIZABAL / REDES";global.nota_texto="Desde el NOC vi caer los enlaces uno por uno: primero el Piso 1, luego el lobby, luego todo. El router del sotano todavia responde al ping, asi que el parqueadero tiene energia.\n\nSi una cerradura te pide una mascara o una subred, cuenta los bits con calma: son 32, ni uno mas.\n\nFragmento 10/14 de la clave: _";return;}
        if(_clave=="prof_sepulveda"){global.nota_titulo="PROF. JHEIMER JULIAN SEPULVEDA / ARQ. EMPRESARIAL";global.nota_texto="En esta mesa presente la arquitectura objetivo de LabGit: negocio, datos, aplicaciones y tecnologia, todo alineado. Nadie modelo la capa humana.\n\nEl estado actual es este: puertas selladas y pasillos vacios. El estado objetivo es la salida. La brecha la cierras tu, piso por piso.\n\nFragmento 11/14 de la clave: V";return;}
        if(_clave=="prof_montes"){global.nota_titulo="PROF. JOSE ALBEIRO MONTES / TECNOLOGIAS WEB";global.nota_texto="La intranet de LabGit carga a ratos: HTML sin estilos y un formulario de 'reporte de incidente' que nadie envio. Lo envie yo. Respuesta del servidor: 503.\n\nSi una cerradura te pregunta por la web, recuerda que el navegador siempre pide y el servidor siempre responde... cuando puede.\n\nFragmento 12/14 de la clave: I";return;}
        if(_clave=="prof_aorozco"){global.nota_titulo="PROF. ANYELA LORENA OROZCO / FUNDAMENTOS";global.nota_texto="Vine a dictar un taller de logica para los nuevos de LabGit. En la pizarra quedo el primer ejercicio: si hay energia Y codigo, la puerta abre.\n\nSi algo te bloquea, vuelve a lo basico: lee el problema, identifica las variables y prueba paso a paso. Todo programa complejo empieza con un ciclo bien escrito.\n\nFragmento 13/14 de la clave: V";return;}
        if(_clave=="prof_palacios"){global.nota_titulo="PROF. CESAR AUGUSTO PALACIOS / NUBE";global.nota_texto="Las copias de seguridad estaban en la nube. El problema es que la nube estaba en este centro de datos. Replique lo que pude a otra region antes del apagon: los datos de LabGit sobreviviran aunque el edificio no.\n\nSi una cerradura te habla de disponibilidad, recuerda: en serie se multiplica, y nada es cien por ciento.\n\nFragmento 14/14 de la clave: E";return;}
        // 0.83: diario de Tomas, tecnico de I+D (cuatro entradas de P4 a P2; la letra se degrada con la infeccion).
        if(_clave=="diario_tecnico_1"){global.nota_titulo="DIARIO DE TOMAS / 1";global.nota_texto="Primer dia en el proyecto R.P.D. El director nos reunio en el laboratorio de I+D del Piso 1 y nos hizo firmar un anexo de doce paginas. Nadie lo leyo.\n\nEl trabajo parece sencillo: alimentar las muestras con los modelos del Primer Compilador y anotar como responden. Responden. Demasiado.\n\nCuando acerque la mano al vidrio, el tejido se movio hacia ella. Martinez se rio. Yo no.\n\nMe cambio aqui, en el taller del Piso 2: los de I+D siguen en obras. Aqui nadie revisa nada.";return;}
        if(_clave=="diario_tecnico_2"){global.nota_titulo="DIARIO DE TOMAS / 2";global.nota_texto="La muestra 17 rompio su contenedor esta noche. Martinez se corto con el vidrio. Dice que no es nada; el director le dio la tarde libre y nos pidio no anotarlo en el registro.\n\nLo anoto aqui. Fotocopio esta pagina por si alguien pregunta algun dia.\n\nMartinez tenia fiebre al irse. A mi me pica la muneca desde ayer. Sera el guante.";return;}
        if(_clave=="diario_tecnico_3"){global.nota_titulo="DIARIO DE TOMAS / 3";global.nota_texto="Martinez no volvio. Su telefono sigue sonando dentro de su taquilla.\n\nEl director anuncio un 'simulacro de evacuacion' para manana a las 11. Durante el simulacro debemos abrir la ventilacion del Piso 1 'para comprobar los filtros'.\n\nLos filtros no estan instalados. Se lo dije. Me miro un rato largo y contesto: siete minutos y ya.\n\nMe pica todo el brazo. Tengo hambre todo el tiempo. Hoy me comi el almuerzo de dos personas.";return;}
        if(_clave=="diario_tecnico_4"){global.nota_titulo="DIARIO DE TOMAS / 4";global.nota_texto="abri la ventilacion. a las 11. como dijo el.\n\nun chico de la 5 pasaba por el pasillo con dos cafes. leo, decia su credencial. le sonrei. el tosio.\n\npica\npica mucho\nme rasque el brazo hasta el hueso y no salio sangre\n\nhambre\n\nel chico de los cafes olia bien\n\nperdon";return;}
        if(string_pos("f2_secreto_",_clave)==1) {
            var _s=tlc_f2_secrets();for(var _i=0;_i<6;_i++)if(_clave=="f2_secreto_"+string(_i)){global.nota_titulo=_s[_i][3];global.nota_texto=_s[_i][4];return;}
        }

        global.nota_titulo="NOTA DE LEO";
        global.nota_texto="Las escaleras de emergencia del ala oeste siguen abiertas: son lo unico que funciona. Baja a infraestructura, en el Piso 2. La tarjeta de mantenimiento esta en la jaula de racks, y la jaula no se abre sin energia. No uses el ascensor.";
        // v1.1: Leo antes del final.
        if(_clave=="leo_mensaje") {
            global.nota_titulo="LEO / 15:06";
            global.nota_texto="Baje por las escaleras. Tengo tus llaves, te espero en el carro. No me siento bien.\n\nEscribiendo...\n\n(No llega nada mas.)";
        }
        if(_clave=="p3_panuelo") {
            global.nota_titulo="UN PANUELO EN LA ESCALERA";
            global.nota_texto="Un panuelo de tela con una L bordada en la esquina. Es de Leo: lo saco esta manana para la tos.\n\nEsta empapado de sangre, todavia humeda. Hay gotas escalera abajo, cada vez mas separadas, como si quien las dejo bajara cada vez mas rapido.";
        }
        if(_clave=="p3_ticket") {
            global.nota_titulo="TICKET #4127 / MESA DE AYUDA";
            global.nota_texto="Prioridad: CRITICA. Estado: sin asignar.\n\nAsunto: la zona de estudio se cerro sola con gente dentro.\n\nDescripcion: el cierre de emergencia bloqueo la puerta de la zona de estudio. La llave de repuesto la tiene QA (sala de QA y pruebas, ala oeste, junto a las escaleras); su puerta pide el codigo de siempre.\n\nNota: alguien dejo un pase de recepcion en el cubiculo 5. Sin pase, el control de las escaleras no deja bajar al lobby.";
        }
        if(_clave=="p1_sofia") {
            global.nota_titulo="SOFIA / 15:42";
            global.nota_texto="Estoy en casa. Cerre puertas y ventanas. Escucho las sirenas, pero aqui estoy bien. No intentes llamarme si necesitas estar en silencio. Solo vuelve. Te amo.\n\nAlan: Estoy en recepcion. Ya casi llego al carro.";
        }
        if(_clave=="p1_informe") {
            global.nota_titulo="LEO / MENSAJE SIN ENVIAR";
            global.nota_texto="Alan, baje al parqueadero. No estoy bien. Me cuesta recordar por que vine. Si llegas, no te acerques hasta que yo te hable.\n\nEl director decia que el Primer Compilador abre el sotano. Tres modulos. Yo solo encontre las ranuras vacias.";
        }
        if(_clave=="dir_nota") {
            global.nota_titulo="MEMORANDO / DIRECCION";
            global.nota_texto="El director ordeno cerrar las plantas antes de informar al personal. Su escolta dejo una reserva de municion en el ala este.\n\nLos contratos originales del proyecto estan en la caja fuerte del archivo privado, tras el panel de la pared.";
        }
        if(_clave=="sot_tec") {
            global.nota_titulo="PANEL DE LA SALA TECNICA";
            global.nota_texto="PRIMER COMPILADOR: EN LINEA. Energia auxiliar restaurada en la sala tecnica. Ascensores: SIN SERVICIO.\n\nPegado al panel: 'Si estas leyendo esto, ya no queda nadie arriba. Sal por el parqueadero.'";
        }
        if(_clave=="sot_escalera") {
            global.nota_titulo="ESCALERA DE EMERGENCIA";
            global.nota_texto="La puerta esta soldada desde este lado. Alguien escribio con pintura: 'NO SUBAN. ARRIBA YA NO QUEDA NADIE.'\n\nLa unica salida es el parqueadero.";
        }
        if(_clave=="sot_rampa") {
            global.nota_titulo="RAMPA VEHICULAR";
            global.nota_texto="La barrera de la cuarentena esta soldada. Al otro lado se oyen sirenas y helicopteros. Por aqui no sale nadie: solo queda tu carro... y que alguien abra la barrera desde dentro.";
        }
        if(_clave=="sot_garaje") {
            global.nota_titulo="NOTA EN EL PARABRISAS";
            global.nota_texto="'Siete minutos. Ese era el plan: sellar, esperar, salir por aqui.'\n\nEl director nunca llego a su auto. Las llaves siguen puestas, pero el motor no arranca.";
        }
        if(_clave=="p1_puertas") {
            global.nota_titulo="PUERTAS PRINCIPALES";
            global.nota_texto="Las puertas de vidrio estan selladas con persianas de seguridad. Al otro lado, la calle esta llena de luces de emergencia.\n\nLa unica salida es el sotano.";
        }
        if(_clave=="p1_exposicion") {
            global.nota_titulo="EL PRIMER COMPILADOR";
            global.nota_texto="La primera maquina de LabGit compilo su primer programa en este mismo edificio. Hoy es un monumento.\n\nPlaca tecnica: 'Su base aloja el acceso de mantenimiento al sotano. Se activa con los tres modulos de nucleo: RED, DATOS y LOGICA.'";
        }
        if(_clave=="p1_cctv") {
            global.nota_titulo="CAMARAS DEL EDIFICIO";
            global.nota_texto="Los monitores muestran cada planta. Las ranuras del monumento se ven en primer plano.";
        }
        if(_clave=="p1_vigilante") {
            global.nota_titulo="CUADERNO DEL VIGILANTE NOCTURNO";
            global.nota_texto="Llevo veinte anos en este edificio. Esta tarde sellaron las puertas sin avisarnos.\n\nSi alguien lee esto: el sotano es la salida. El monumento lo abre. Los modulos los repartio el director por las plantas para que nadie saliera sin su permiso.";
        }
        if(_clave=="p1_cctv") {
            var _f=tlc_monumento_faltan();
            if(tlc_llave("monumento_activado"))global.nota_texto+="\n\nEl monumento ya esta activo: el acceso de mantenimiento de su base esta abierto.";
            else global.nota_texto+=_f==""?"\n\nLas tres ranuras estan listas: tienes todos los modulos.":"\n\nModulos que faltan: "+_f+".";
        }
        if(_clave=="p4_noc") {
            global.nota_titulo="CAMARAS / NOC";
            global.nota_texto="Doce pantallas. Once muestran pasillos vacios. La ultima enfoca el atrio del lobby: el monumento al Primer Compilador tiene tres ranuras, iluminadas en rojo.\n\nEtiqueta en la consola: 'Modulos de nucleo RED / DATOS / LOGICA. Sin los tres, el acceso de mantenimiento del atrio no abre.'";
        }
        if(_clave=="p4_sysadmin") {
            global.nota_titulo="PC DEL ADMINISTRADOR";
            global.nota_texto="Usuario: admin. Clave: compilar. Acceso concedido.\n\nNota abierta en pantalla: 'El rack 7 de los servidores antiguos no es un rack. Si alguien pregunta, no existe. - Direccion'";
        }
        if(_clave=="p4_cintas") {
            global.nota_titulo="REGISTRO DE COPIAS";
            global.nota_texto="Ultima copia completa: hace 6 dias. Copia incremental de hoy: FALLIDA (15:02).\n\nNota: 'Guardad los discos de respaldo. Si cae el sistema, es lo unico que queda.'\n\nA lapiz, en el margen: 'La cinta 0001 sigue en el cuarto de cintas, junto al armario del fondo.'";
        }
        if(_clave=="p5_leo") {
            global.nota_titulo="DESPACHO DE LEO";
            global.nota_texto="Ranking de cafes de la semana: 1. La maquina del lobby (no). 2. El de Alan (peor). 3. El mio.\nApuesta: si el despliegue del viernes sale sin errores, Alan paga una semana entera.\n\nDebajo, con prisa: 'Me duele la cabeza desde el simulacro de las 11. Si me pongo raro, no me dejes conducir.'";
        }
        if(_clave=="p5_pizarra") {
            global.nota_titulo="PIZARRA DEL OPEN PLAN";
            global.nota_texto="Diagrama de flujo de la cerradura:\nleer tarjeta -> si tarjeta valida Y hay energia -> abrir; si no -> registrar intento.\n\nAlguien subrayo: AND (&&) exige que AMBAS condiciones sean verdaderas.";
        }
        if(_clave=="p5_agenda") {
            global.nota_titulo="AGENDA DE LA SECRETARIA";
            global.nota_texto="15:00 Protocolo con direccion (no molestar).\n15:20 El director pide que nadie use su bano. Dice que el espejo 'no refleja lo que deberia'.\n15:30 Cancelar todas las reuniones de la tarde.";
        }
        if(_clave=="p5_director") {
            global.nota_titulo="DIARIO DEL DIRECTOR";
            global.nota_texto="Dia 3 del despliegue. El protocolo de siete minutos funciona en el laboratorio, no en personas. Ordene sellar las plantas antes de avisar.\n\nLos tres modulos del Primer Compilador abren el acceso de mantenimiento bajo el atrio. Lo disene asi por si algun dia habia que salir sin pasar por recepcion.";
        }
        if(_clave=="p5_planos") {
            global.nota_titulo="PLANOS DE LA TORRE / LABGIT";
            global.nota_texto="Planta de direccion: nucleo con dos ascensores en el centro, frente a la plaza del logo. Escaleras de emergencia en el ala oeste y terraza al sur. Las plantas de abajo repiten el casco.\n\nA lapiz: 'llave de Vigilancia (lobby) -> en este archivo'.";
        }
        if(_clave=="p5_jefe") {
            global.nota_titulo="NOTA DEL JEFE DE DESARROLLO";
            global.nota_texto="Servidor de sistemas del Piso 2: usuario admin, clave 'compilar'. Cambiadla despues del despliegue.\n\n(No la cambiamos.)";
        }
        if(_clave=="p5_aula") {
            global.nota_titulo="PIZARRA DEL AULA";
            global.nota_texto="mientras (puerta cerrada) hacer\n    intentar diagnostico\n    si errores >= 2 entonces alarma\nfin mientras\n\nRecuerda: = asigna un valor, == compara dos valores.";
        }
        if(_clave=="p4_informe" || _clave=="p3_guia") {
            global.nota_texto+="\n\nSHIFT + WASD: pasos silenciosos a media velocidad. Azul: atraido por la linterna. Ambar: oye mas lejos; detecta de cerca. Paredes: bloquean vista, no ruido.";
        }
}

function tlc_notas_leidas() {
    var _ids=["leo_credencial","leo_mensaje","p4_cinta_0001","p3_ticket","p3_panuelo","dir_contrato","prof_villegas","prof_bermon","prof_duque","prof_morozco","prof_uribe","prof_tabares","prof_zapata","prof_cardona","prof_valencia","prof_aristizabal","prof_sepulveda","prof_montes","prof_aorozco","prof_palacios","sot_tec","sot_rampa","sot_escalera","sot_garaje","p1_puertas","p1_exposicion","p1_cctv","p1_vigilante","p4_noc","p4_sysadmin","p4_cintas","p5_leo","p5_pizarra","p5_agenda","p5_director","p5_planos","p5_jefe","p5_aula","pas_nota","p1_sofia","p1_informe","dir_nota","f2_secreto_0","f2_secreto_1","f2_secreto_2","f2_secreto_3","f2_secreto_4","f2_secreto_5","diario_tecnico_1","diario_tecnico_2","diario_tecnico_3","diario_tecnico_4"],_lista=[];
    for(var _i=0;_i<array_length(_ids);_i++) {
        var _key="leida_"+_ids[_i];
        if(variable_struct_exists(global.llaves,_key) && variable_struct_get(global.llaves,_key)==true)_lista[array_length(_lista)]=_ids[_i];
    }
    return _lista;
}

function tlc_nota_leida(_clave) {
    var _key="leida_"+_clave;
    return variable_struct_exists(global.llaves,_key) && variable_struct_get(global.llaves,_key)==true;
}
function tlc_nota_registrar(_clave) {
    var _relectura=tlc_nota_leida(_clave);
    variable_struct_set(global.llaves,"leida_"+_clave,true);
    tlc_aviso(_relectura?"Documento ya archivado en J > NOTAS.":"Nota archivada en J > NOTAS. Guarda en un refugio para conservarla.");
    if(!_relectura && string_pos("prof_",_clave)==1)tlc_profesores_revisar();
}
function tlc_profesores() {
    return ["villegas","bermon","duque","morozco","uribe","tabares","zapata","cardona","valencia","aristizabal","sepulveda","montes","aorozco","palacios"];
}
function tlc_profesores_leidos() {
    var _p=tlc_profesores(),_n=0;
    for(var _i=0;_i<array_length(_p);_i++)if(tlc_nota_leida("prof_"+_p[_i]))_n++;
    return _n;
}
/// Con las catorce notas, ALAN_OS compila la clave y abre a distancia la sala de profesores de P1.
function tlc_profesores_revisar() {
    var _n=tlc_profesores_leidos();
    if(_n<14) {tlc_aviso("Fragmento de clave archivado: "+string(_n)+" / 14 profesores.");return;}
    if(tlc_llave("notas_profesores"))return;
    variable_struct_set(global.llaves,"notas_profesores",true);
    variable_struct_set(global.llaves,"secreto_p1_profesores",true);
    with(obj_tlc_obstaculo) if(variable_instance_exists(id,"secreto") && secreto=="secreto_p1_profesores") instance_destroy();
    tlc_sonido("secreto");
    tlc_aviso("ALAN_OS compilo la clave COMPILA_Y_VIVE. Un mecanismo se abre en la sala de exposiciones del lobby.");
}

// Derived from campaign facts: never writes progression or a second save state.
function tlc_etapa() {
    if(tlc_llave("campana_completada"))return 7;
    if(tlc_leo_derrotado())return 6;
    if(tlc_llave("monumento_activado") || tlc_llave("llave_parqueadero"))return 5;
    if(tlc_llave("pase_recepcion"))return 4;
    if(tlc_llave("fusible_p2"))return 3;
    if(tlc_llave("tarjeta_p3"))return 2;
    if((variable_struct_exists(global.visitados,"rm_escaleras") && global.visitados.rm_escaleras)
       || (variable_struct_exists(global.visitados,"rm_infraestructura") && global.visitados.rm_infraestructura)
       || (variable_struct_exists(global.visitados,"rm_p4") && global.visitados.rm_p4))return 1;
    return 0;
}
function tlc_objetivo() {
    var _etapa=tlc_etapa();
    var _titulos=["Encuentra la escalera de servicio","Recupera la tarjeta de mantenimiento","Recupera el fusible de emergencia","Busca el pase de recepcion","Activa el Primer Compilador","Encuentra a Leo","Regresa al carro","De vuelta con Sofia"];
    var _destinos=["rm_p4","rm_p4","rm_p3","rm_p2","rm_p1","rm_sotano","rm_sotano","rm_final"];
    var _pistas=["Revisa los cajones de tu oficina: linterna, cuchillo y llave del archivo. Guarda en la sala segura 518 y baja por la escalera de servicio 524.","La tarjeta esta en el cuarto electrico 407 de P4, en la banda central del ala oeste, tras una puerta electronica.","El fusible esta en la hemeroteca 306 de P3. Su llave esta en el almacen 404 de P4, que se abre con la llave # del taller 406.","El pase esta en la unidad de cuarentena 215 de P2, al sur de la sala de espera. Su llave esta en la enfermeria 210.","Encaja los tres modulos (RED de P4, DATOS de P3, LOGICA de P2) en el monumento del vestibulo de P1. Vigilancia 109 muestra los que faltan.","Baja por el acceso de mantenimiento del monumento. Guarda en la garita S4 (parqueadero B) y llama a Leo con E.","Recoge las llaves que Leo dejo caer. El carro esta en la plaza 17, al este del parqueadero B.","La ruta principal ha terminado. Puedes volver a jugar desde el titulo."];
    return {etapa:_etapa,titulo:_titulos[_etapa],destino:_destinos[_etapa],pista:_pistas[_etapa]};
}
function tlc_ruta_objetivo(_destino) {
    var _actual=room_get_name(room);
    if(tlc_f2_extra(_actual))return "Explora esta sala. La salida inferior izquierda vuelve al sector principal.";
    if(_destino=="rm_hemeroteca" && _actual=="rm_datos")return "La puerta de hemeroteca esta al norte del ala este; requiere llave del almacen P4.";
    if(_destino=="rm_cuarentena" && _actual=="rm_laboratorio")return "Entra a enfermeria por el norte del ala este y busca la llave de cuarentena.";
    if(_destino=="rm_vigilancia" && _actual=="rm_recepcion")return "Entra a vigilancia por el norte del ala este. Llave: archivo de proyectos 523 de P5.";

    if(_actual==_destino)return "Estas en el sector del objetivo.";
    switch(_actual) {
        case "rm_oficina_alan":return "Hackea la puerta central y usa la salida sur hacia Security.";
        case "rm_p5":
            if(_destino=="rm_vigilancia" && !tlc_llave("llave_vigilancia"))return "La llave de vigilancia esta en el archivo de proyectos 523 (pasillo norte, ala este). Se abre con la llave del archivo.";
            if(!global.super.linterna || !global.super.cuchillo)return "Revisa los tres cajones de tu oficina 501 (E). Cada uno pide un diagnostico distinto.";
            return "Guardado y baul: sala segura 518 (pasillo sur). Escalera de servicio 524: al sur, junto a la terraza.";
        case "rm_p5_s1":return "Sal al pasillo sur. La escalera de servicio 524 esta al fondo del ala este.";
        case "rm_p4":
            if(!tlc_llave("tarjeta_p3"))return "Cuarto electrico 407: banda central del ala oeste, puerta electronica desde el pasillo norte.";
            if(!tlc_llave("llave_hemeroteca"))return "Taller 406 (sur): llave #. Con ella, almacen 404: llave de hemeroteca. Luego baja a P3.";
            return "Baja a P3 por la escalera de servicio 524 (sur). El lector acepta tu tarjeta.";
        case "rm_p2":
            if(!tlc_llave("modulo_logica"))return "Laboratorio 201 (noroeste, puerta electronica): modulo LOGICA. Sala segura: consultorio 211 (pasillo norte).";
            if(!tlc_llave("pase_recepcion"))return "Enfermeria 210: llave de cuarentena. La cuarentena 215 se abre desde la sala de espera (oeste).";
            return "Baja a P1 por la escalera de servicio 524 (sur) con el pase.";
        case "rm_p2_s3":return "Sal al pasillo norte de P2. La escalera de servicio 524 esta al sur, por el pasillo transversal este.";
        case "rm_p1":
            if(tlc_llave("monumento_activado"))return "El acceso de mantenimiento esta abierto en la base del monumento. Bajalo para llegar al sotano.";
            if(tlc_monumento_faltan()!="")return "Faltan modulos: "+tlc_monumento_faltan()+". Vigilancia 109 los muestra.";
            return "Examina El Primer Compilador, en el centro del vestibulo.";
        case "rm_sotano":
            if(tlc_leo_derrotado())return "Tu carro esta en la plaza 17, al este del parqueadero B.";
            return "Cruza el vestibulo de ascensores al parqueadero B. Garita S4 para guardar; Leo esta al oeste.";
        case "rm_sotano_s4":return "Sal al parqueadero B. Leo te espera al oeste; tu carro, en la plaza 17 al este.";
        case "rm_p4_s2":return "Sal al pasillo de servicio. La escalera 524 esta al este, junto a los banos.";
        case "rm_p3":
            if(!tlc_llave("fusible_p2"))return "Hemeroteca 306: pasillo norte. Se abre con la llave de hemeroteca del almacen 404 de P4.";
            return "Con el fusible, baja a P2 por la escalera de servicio 524 (sur).";
        case "rm_security":return "Recoge equipo y guarda. Sal por el extremo inferior derecho al pasillo.";
        case "rm_pasillo":return "Cruza el pasillo hasta la escalera del extremo inferior derecho.";
        case "rm_escaleras":
            if(_destino=="rm_infraestructura")return "Usa el acceso P4 de la esquina inferior derecha.";
            if(_destino=="rm_datos" || _destino=="rm_hemeroteca")return "Usa el lector P3 de la esquina superior derecha.";
            return "Usa el acceso P2 de la esquina inferior izquierda; de alli baja a P1.";
        case "rm_infraestructura":
        case "rm_datos":return "Vuelve a las escaleras por la salida inferior izquierda.";
        case "rm_laboratorio":
            if(_destino=="rm_recepcion" || _destino=="rm_parqueadero")return "Baja a P1 por la salida inferior derecha del laboratorio.";
            return "Regresa a las escaleras por la salida inferior izquierda.";
        case "rm_recepcion":
            if(_destino=="rm_parqueadero")return "Guarda en el refugio oeste; sal al parqueadero por el sureste.";
            return "Sube a P2 por la salida inferior izquierda.";
        case "rm_parqueadero":return "Regresa a P1 por la salida inferior izquierda.";
        case "rm_direccion":return "El despacho es opcional. La puerta doble del recibidor vuelve a la antesala de direccion de P5.";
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
    if(((room==rm_parqueadero || room==rm_sotano) && tlc_llave("combate_leo") && !tlc_leo_derrotado())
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
            draw_set_color(c_gray);draw_text(32,261,"Guardar es manual: salas seguras 518 (P5), 418 (P4), 211 (P2) y garita S4 (sotano).");
            draw_text(32,281,"El diario pausa la accion; abrir un hackeo no la pausa.");break;
        case 1:
            var _hitos=["Llegar a la escalera de servicio","Conseguir tarjeta P3","Recuperar fusible P2","Conseguir pase P1","Activar el Primer Compilador","Resolver encuentro con Leo","Alcanzar el carro"];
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
function tlc_resumen_final() {
    var _dificultades=["Facil","Normal","Dificil","Profesional"],_z=tlc_zonas_exploradas();
    return [
        "Dificultad: "+_dificultades[global.super.dificultad]+"   |   Semestre: "+string(tlc_hack_semestre())+"   |   Salud al salir: "+string(global.super.vida)+" / "+string(global.super.maxima),
        "Salas exploradas: "+string(_z[0])+" / "+string(_z[1]),
        "Salas secretas: "+string(tlc_mapa_secretos_total())+" / "+string(tlc_mapa_secretos_max())+"   |   Expedientes: "+string(tlc_expedientes_total())+" / 6",
        "Figuras Momo: "+string(tlc_momo_total())+" / 20   |   Notas de profesores: "+string(tlc_profesores_leidos())+" / 14",
        "Director: "+(tlc_director_derrotado()?"derrotado":"sin enfrentar")+"   |   Recuerdo de Leo: "+(tlc_llave("credencial_leo")?"recogido":"no recogido")
    ];
}

function tlc_momo_sector(_sector) {
 var _i=tlc_f2_room_index(_sector);if(_i<0)return {recogidos:0,total:0};
 var _k=tlc_momo_id(_i+1);return {recogidos:variable_struct_exists(global.recogidos,_k) && variable_struct_get(global.recogidos,_k)?1:0,total:1};
}

function tlc_nota_texto(_clave) {
        global.nota_clave=_clave;   // 0.83: soporte del documento (tlc_doc_meta)
        if(_clave=="leo_credencial"){global.nota_titulo="CREDENCIAL DE LEO";global.nota_texto="LabGit / Desarrollo de software. Leo - piso 5, despacho 502.\n\nPegada detras, una foto del primer dia: Leo y Alan delante del Primer Compilador, con dos cafes. Escrito a mano: 'Socio, el de manana lo pagas tu.'";return;}
        if(_clave=="p4_cinta_0001"){global.nota_titulo="CINTA 0001 / PRIMER COMPILADOR";global.nota_texto="La primera copia de seguridad de LabGit, de cuando el Primer Compilador era una sola maquina en un garaje.\n\nEtiqueta a mano: Si alguna vez todo falla, empezad de nuevo desde aqui. El primer programa no saludaba al mundo: aprendia de el.";return;}
        if(_clave=="p3_caja_b"){global.nota_titulo="LIBRO DE CAJA B";global.nota_texto="Pagos mensuales fuera de contabilidad: PROYECTO R.P.D., I+D, P2. Cada uno, firmado con las mismas iniciales: G.A.O.\n\nUltima anotacion, de hace una semana: Ampliacion de muestras. No informar al comite.";return;}
        if(_clave=="p2_paciente_cero"){global.nota_titulo="RADIOGRAFIA / PACIENTE 0";global.nota_texto="Investigador de I+D, turno nocturno. Ingreso hace tres dias por fiebre y confusion.\n\nEn la placa, el torax muestra un tejido que no deberia estar ahi, enroscado alrededor de la columna. Nota del radiologo: avisar a direccion, NO a sanidad.";return;}
        if(_clave=="dir_contrato"){global.nota_titulo="CONTRATO / PROYECTO COMPILA";global.nota_texto="Entre LabGit y un cliente sin nombre. Objeto: adaptar los modelos del Primer Compilador al tejido vivo.\n\nClausula 14: en caso de contencion fallida, direccion sellara el edificio desde dentro. Firmado: German Augusto Osorio.";return;}
        // 0.64: notas de los catorce profesores invitados a la jornada (cada una guarda un fragmento de la clave).
        if(_clave=="prof_villegas"){global.nota_titulo="PROF. EDUARDO JOSE VILLEGAS / ALGORITMOS";global.nota_texto="Me encerre en el auditorio despues de la charla de la manana; nadie alcanzo a hacer preguntas. Si lees esto, piensa como un algoritmo: divide el problema, resuelve las partes y no repitas trabajo. Las cerraduras de LabGit premian a quien piensa antes de teclear.\n\nLos catorce profesores invitados a la jornada dejamos un compendio con la solucion de cada cerradura en la sala de profesores, detras de la sala de visitas de P1. Cada uno guardo un fragmento de la clave.\n\nFragmento 1/14 de la clave: C";return;}
        if(_clave=="prof_bermon"){global.nota_titulo="PROF. LEONARDO BERMON / ING. DE SOFTWARE";global.nota_texto="La reunion de requisitos termino en gritos y luego en silencio. Nadie documento el brote; nadie documenta nada nunca. Un tal Leo, de la 502, decia en el cafe que su mejor amigo era el unico que escribia pruebas.\n\nLas cerraduras de este piso preguntan por procesos, patrones y pruebas. Lee el enunciado completo, como un requisito: lo que no esta escrito no existe.\n\nFragmento 2/14 de la clave: O";return;}
        if(_clave=="prof_duque"){global.nota_titulo="PROF. NESTOR DARIO DUQUE / MINERIA DE DATOS";global.nota_texto="Los registros de acceso cuentan la historia mejor que nadie. Agrupe los incidentes por sala y todos los caminos llevan a I+D, tres dias antes de la evacuacion. Los datos no mienten; solo hay que limpiarlos primero.\n\nSi una cerradura te pide una metrica, escribe la formula en un papel antes de responder. Precision no es lo mismo que exhaustividad.\n\nFragmento 3/14 de la clave: M";return;}
        if(_clave=="prof_morozco"){global.nota_titulo="PROF. MAURICIO OROZCO / ESTRUCTURAS DE DATOS";global.nota_texto="Organizamos a los sobrevivientes como una cola: el primero que llego fue el primero en salir por la escalera de servicio. Funciono hasta que alguien se colo.\n\nSi una cerradura te pide recorrer un arbol o evaluar una pila, dibuja la estructura. La memoria engana cuando hay miedo. Yo me quedo a cerrar la puerta.\n\nFragmento 4/14 de la clave: P";return;}
        if(_clave=="prof_uribe"){global.nota_titulo="PROF. ANA LORENA URIBE / SISTEMAS OPERATIVOS";global.nota_texto="El control de accesos sigue vivo: cada puerta es un proceso bloqueado que espera una senal. Mate todos los procesos que pude, pero el sistema se reinicia solo cada pocos minutos.\n\nSi una cerradura te pide un comando, piensa en Linux: casi todo es un archivo. Y no corras nada como root si no sabes lo que hace.\n\nFragmento 5/14 de la clave: I";return;}
        if(_clave=="prof_tabares"){global.nota_titulo="PROF. VALENTINA TABARES / BASES DE DATOS";global.nota_texto="Consulte la base de empleados antes de que cayera la red. SELECT nombre FROM empleados WHERE estado = 'evacuado' devolvio muy pocas filas.\n\nLas cerraduras de administracion aceptan consultas completas: escribe las palabras clave y los nombres de tablas y columnas tal como te los dan. Y recuerda que un UPDATE sin WHERE cambia la tabla entera.\n\nFragmento 6/14 de la clave: L";return;}
        if(_clave=="prof_zapata"){global.nota_titulo="PROF. CARLOS ANDRES ZAPATA / VIDEOJUEGOS";global.nota_texto="La recreativa todavia funciona. Me quede mirando el GAME OVER mas tiempo del que admitiria en clase. Esto se parece demasiado a un survival horror: recursos escasos, puertas con acertijos, salas seguras y monstruos que oyen tus pasos.\n\nSi sales, ya sabes como se disena la tension: cada sonido es una mecanica. Camina despacio.\n\nFragmento 7/14 de la clave: A";return;}
        if(_clave=="prof_cardona"){global.nota_titulo="PROF. LUZ STELLA CARDONA / GESTION DE PROYECTOS";global.nota_texto="Riesgo registrado hace un mes: 'contencion del laboratorio de I+D'. Probabilidad baja, impacto alto, respuesta: aceptar. Nadie lo escalo.\n\nHice un cronograma de evacuacion con su ruta critica: la escalera de servicio es la unica actividad sin holgura. No te desvies de ella sin una buena razon.\n\nFragmento 8/14 de la clave: _";return;}
        if(_clave=="prof_valencia"){global.nota_titulo="PROF. FRANCISCO JAVIER VALENCIA / AUDITORIA";global.nota_texto="Los registros muestran que alguien con credenciales de administrador desactivo los controles del biobanco a las 6:12 a. m. Segregacion de funciones: inexistente. El dinero salia de la tesoreria, de una camara acorazada tras el panel de su pared sur.\n\nLas cerraduras de este piso evaluan controles. Desconfia de la respuesta comoda.\n\nFragmento 9/14 de la clave: Y";return;}
        if(_clave=="prof_aristizabal"){global.nota_titulo="PROF. LUZ ANGELA ARISTIZABAL / REDES";global.nota_texto="Desde el NOC vi caer los enlaces uno por uno: primero P2, luego el atrio, luego todo. El router del sotano todavia responde al ping, asi que el parqueadero tiene energia.\n\nSi una cerradura te pide una mascara o una subred, cuenta los bits con calma: son 32, ni uno mas.\n\nFragmento 10/14 de la clave: _";return;}
        if(_clave=="prof_sepulveda"){global.nota_titulo="PROF. JHEIMER JULIAN SEPULVEDA / ARQ. EMPRESARIAL";global.nota_texto="En esta mesa presente la arquitectura objetivo de LabGit: negocio, datos, aplicaciones y tecnologia, todo alineado. Nadie modelo la capa humana.\n\nEl estado actual es este: puertas selladas y pasillos vacios. El estado objetivo es la salida. La brecha la cierras tu, piso por piso.\n\nFragmento 11/14 de la clave: V";return;}
        if(_clave=="prof_montes"){global.nota_titulo="PROF. JOSE ALBEIRO MONTES / TECNOLOGIAS WEB";global.nota_texto="La intranet de LabGit carga a ratos: HTML sin estilos y un formulario de 'reporte de incidente' que nadie envio. Lo envie yo. Respuesta del servidor: 503.\n\nSi una cerradura te pregunta por la web, recuerda que el navegador siempre pide y el servidor siempre responde... cuando puede.\n\nFragmento 12/14 de la clave: I";return;}
        if(_clave=="prof_aorozco"){global.nota_titulo="PROF. ANYELA LORENA OROZCO / FUNDAMENTOS";global.nota_texto="Vine a dictar un taller de logica para los nuevos de LabGit. En la pizarra quedo el primer ejercicio: si hay energia Y codigo, la puerta abre.\n\nSi algo te bloquea, vuelve a lo basico: lee el problema, identifica las variables y prueba paso a paso. Todo programa complejo empieza con un ciclo bien escrito.\n\nFragmento 13/14 de la clave: V";return;}
        if(_clave=="prof_palacios"){global.nota_titulo="PROF. CESAR AUGUSTO PALACIOS / NUBE";global.nota_texto="Las copias de seguridad estaban en la nube. El problema es que la nube estaba en este centro de datos. Replique lo que pude a otra region antes del apagon: los datos de LabGit sobreviviran aunque el edificio no.\n\nSi una cerradura te habla de disponibilidad, recuerda: en serie se multiplica, y nada es cien por ciento.\n\nFragmento 14/14 de la clave: E";return;}
        // 0.83: diario de Tomas, tecnico de I+D (cuatro entradas de P4 a P2; la letra se degrada con la infeccion).
        if(_clave=="diario_tecnico_1"){global.nota_titulo="DIARIO DE TOMAS / 1";global.nota_texto="Primer dia en el proyecto R.P.D. El director nos reunio en P2 y nos hizo firmar un anexo de doce paginas. Nadie lo leyo.\n\nEl trabajo parece sencillo: alimentar las muestras con los modelos del Primer Compilador y anotar como responden. Responden. Demasiado.\n\nCuando acerque la mano al vidrio, el tejido se movio hacia ella. Martinez se rio. Yo no.\n\nMe cambio aqui, en los vestuarios de P4: los de I+D siguen en obras. Aqui nadie revisa nada.";return;}
        if(_clave=="diario_tecnico_2"){global.nota_titulo="DIARIO DE TOMAS / 2";global.nota_texto="La muestra 17 rompio su contenedor esta noche. Martinez se corto con el vidrio. Dice que no es nada; el director le dio la tarde libre y nos pidio no anotarlo en el registro.\n\nLo anoto aqui. Fotocopio esta pagina por si alguien pregunta algun dia.\n\nMartinez tenia fiebre al irse. A mi me pica la muneca desde ayer. Sera el guante.";return;}
        if(_clave=="diario_tecnico_3"){global.nota_titulo="DIARIO DE TOMAS / 3";global.nota_texto="Martinez no volvio. Su telefono sigue sonando dentro de su taquilla.\n\nEl director anuncio un 'simulacro de evacuacion' para manana a las 11. Durante el simulacro debemos abrir la ventilacion de P2 'para comprobar los filtros'.\n\nLos filtros no estan instalados. Se lo dije. Me miro un rato largo y contesto: siete minutos y ya.\n\nMe pica todo el brazo. Tengo hambre todo el tiempo. Hoy me comi el almuerzo de dos personas.";return;}
        if(_clave=="diario_tecnico_4"){global.nota_titulo="DIARIO DE TOMAS / 4";global.nota_texto="abri la ventilacion. a las 11. como dijo el.\n\nun chico de la 5 pasaba por el pasillo con dos cafes. leo, decia su credencial. le sonrei. el tosio.\n\npica\npica mucho\nme rasque el brazo hasta el hueso y no salio sangre\n\nhambre\n\nel chico de los cafes olia bien\n\nperdon";return;}
        if(string_pos("f2_secreto_",_clave)==1) {
            var _s=tlc_f2_secrets();for(var _i=0;_i<6;_i++)if(_clave=="f2_secreto_"+string(_i)){global.nota_titulo=_s[_i][3];global.nota_texto=_s[_i][4];return;}
        }

        global.nota_titulo="NOTA DE LEO";
        global.nota_texto="La escalera sur esta llena de humo. Usa la escalera de servicio al fondo de este pasillo para bajar a infraestructura, en P4. Busca la tarjeta de mantenimiento tras el acceso electronico. No uses el ascensor.";
        if(_clave=="esc_nota") {
            global.nota_titulo="MANTENIMIENTO / RUTA DE SERVICIO";
            global.nota_texto="P5: oficinas y cuarto de seguridad. P4: infraestructura. El personal tecnico custodia la tarjeta de acceso a plantas inferiores. El acceso al cuarto de extraccion esta protegido por diagnostico electronico. Regresa al cuarto de seguridad 518 de P5 para guardar el progreso.";
        }
        if(_clave=="p4_informe") {
            global.nota_titulo="INFORME DE CONTENCION";
            global.nota_texto="Los ascensores fueron deshabilitados desde direccion. Leo fue visto bajando hacia las plantas inferiores. La tarjeta de mantenimiento esta junto a los equipos del ala este.\n\n";
            global.nota_texto+=variable_struct_exists(global.llaves,"tarjeta_p3")?"Tarjeta recuperada. Regresa a la escalera de servicio y usa el lector de acceso P3. Puedes guardar primero en el cuarto de seguridad de P5.":"Recupera la tarjeta del extremo norte del ala este.";
        }
        if(_clave=="p3_guia") {
            global.nota_titulo="AYUDA SQL / ADMINISTRADOR";
            global.nota_texto="Para consultar una columna: SELECT columna FROM tabla. El lector del archivo acepta una consulta corta sin punto y coma. Necesitas consultar la columna nombre de la tabla empleados.\n\nEl teclado del celular acepta mayusculas o minusculas. ENTER valida; ESC cierra.";
        }
        if(_clave=="p3_informe") {
            global.nota_titulo="REGISTRO DE INCIDENTES / P3";
            global.nota_texto="15:18. Los accesos inferiores perdieron alimentacion. El fusible fue trasladado a hemeroteca. Su llave esta en el almacen de P4.\n\n15:24. Leo cruzo este piso buscando la salida. No respondio cuando lo llamamos.\n\n";
            global.nota_texto+=variable_struct_exists(global.llaves,"fusible_p2")?"Fusible recuperado. Baja a P2 por la escalera de servicio 524.":"La hemeroteca 306 esta en el pasillo norte; su llave, en el almacen 404 de P4 (abre con la llave # del taller).";
        }
        if(_clave=="p2_nota") {
            global.nota_titulo="PROTOCOLO DE CIERRE / P2";
            global.nota_texto="Antes de detener el servicio, bloquea nuevas conexiones y guarda las transacciones pendientes. El lector del laboratorio solicita este orden.\n\nEl pase fue llevado a cuarentena. Su llave esta en la enfermeria 210; la unidad de cuarentena 215 se abre desde la galeria del atrio. La escalera de servicio baja a P1.";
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
            global.nota_texto="PRIMER COMPILADOR: EN LINEA. Energia auxiliar restaurada: montacargas P4-S1 operativo.\n\nPegado al panel: 'Si estas leyendo esto, ya no queda nadie arriba. Sal por el parqueadero.'";
        }
        if(_clave=="sot_rampa") {
            global.nota_titulo="RAMPA VEHICULAR";
            global.nota_texto="La barrera de la cuarentena esta soldada. Al otro lado se oyen sirenas y helicopteros. Por aqui no sale nadie: solo queda tu carro y la salida de emergencia del parqueadero B.";
        }
        if(_clave=="sot_garaje") {
            global.nota_titulo="NOTA EN EL PARABRISAS";
            global.nota_texto="'Siete minutos. Ese era el plan: sellar, esperar, salir por aqui.'\n\nEl director nunca llego a su auto. Las llaves siguen puestas, pero el motor no arranca.";
        }
        if(_clave=="p2_usabilidad") {
            global.nota_titulo="INFORME DE SESION / USABILIDAD";
            global.nota_texto="Sujeto 14: tras la actualizacion, responde a los estimulos con agresividad. El observador pide abrir el espejo y entrar.\n\nNota al margen: 'La sala de observacion esta detras del espejo. No la abras desde este lado.'";
        }
        if(_clave=="p2_observacion") {
            global.nota_titulo="GRABACIONES DE OBSERVACION";
            global.nota_texto="15:01 El sujeto deja de responder.\n15:04 Se levanta. Golpea el espejo.\n15:07 'Siete minutos', dice el director por radio. 'Sellad la planta.'\n\nLa ultima toma muestra a Leo en la sala de espera de la galeria, sujetandose la cabeza.";
        }
        if(_clave=="p2_biobanco") {
            global.nota_titulo="ALARMA DEL CONGELADOR";
            global.nota_texto="Temperatura: -12 C (deberia ser -80). Muestras R.P.D.-01 a R.P.D.-40: COMPROMETIDAS.\n\nAlguien escribio con el dedo en la escarcha: NO ES UN VIRUS.";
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
        if(_clave=="p1_guarderia") {
            global.nota_titulo="DIBUJOS DE LA GUARDERIA";
            global.nota_texto="Una casa, un sol y una figura con bata blanca. Debajo, con letra de nino: 'el doctor dijo que papa solo tenia fiebre'.";
        }
        if(_clave=="p1_vigilante") {
            global.nota_titulo="CUADERNO DEL VIGILANTE NOCTURNO";
            global.nota_texto="Llevo veinte anos en este edificio. Esta tarde sellaron las puertas sin avisarnos.\n\nSi alguien lee esto: el sotano es la salida. El monumento lo abre. Los modulos los repartio el director por las plantas para que nadie saliera sin su permiso.";
        }
        if(_clave=="p1_cctv") {
            var _f=tlc_monumento_faltan();
            global.nota_texto+=_f==""?"\n\nLas tres ranuras estan listas: tienes todos los modulos.":"\n\nModulos que faltan: "+_f+".";
        }
        if(_clave=="p4_noc") {
            global.nota_titulo="CAMARAS / NOC";
            global.nota_texto="Doce pantallas. Once muestran pasillos vacios. La ultima enfoca el atrio de P1: el monumento al Primer Compilador tiene tres ranuras, iluminadas en rojo.\n\nEtiqueta en la consola: 'Modulos de nucleo RED / DATOS / LOGICA. Sin los tres, el acceso de mantenimiento del atrio no abre.'";
        }
        if(_clave=="p4_lucernario") {
            global.nota_titulo="LUCERNARIO";
            global.nota_texto="Bajo el vidrio, tres pisos mas abajo, el vestibulo esta a oscuras. Solo el monumento brilla. Algo se mueve entre las sillas volcadas.";
        }
        if(_clave=="p4_helpdesk") {
            global.nota_titulo="TICKETS PENDIENTES";
            global.nota_texto="#4471 'Mi companero no responde y tiene fiebre' - Prioridad: baja.\n#4472 'Alguien golpea la puerta del cuarto de servidores' - Prioridad: baja.\n#4473 'AYUDA' - Sin asignar.";
        }
        if(_clave=="p4_sysadmin") {
            global.nota_titulo="PC DEL ADMINISTRADOR";
            global.nota_texto="Usuario: admin. Clave: compilar. Acceso concedido.\n\nNota abierta en pantalla: 'El rack 7 de los servidores antiguos no es un rack. Si alguien pregunta, no existe. - Direccion'";
        }
        if(_clave=="p4_cintas") {
            global.nota_titulo="REGISTRO DE COPIAS";
            global.nota_texto="Ultima copia completa: hace 6 dias. Copia incremental de hoy: FALLIDA (15:02).\n\nNota: 'Guardad los discos de respaldo. Si cae el sistema, es lo unico que queda.'\n\nA lapiz, en el margen: 'La cinta 0001 sigue en la boveda, tras el panel del fondo a la derecha.'";
        }
        if(_clave=="p4_montacargas") {
            global.nota_titulo="MONTACARGAS";
            global.nota_texto="Sin energia. Un cartel: 'Solo personal autorizado. Conecta P4 con el sotano.'";
        }
        if(_clave=="p3_rrhh") {
            global.nota_titulo="FICHAS DE PERSONAL";
            global.nota_texto="ALAN MILLER - Ingeniero de sistemas, P5. Contacto de emergencia: Sofia Miller.\n\nLEO - Desarrollador senior, P5. Observaciones de hoy: 'Reporto fiebre y confusion a las 11:20, tras el simulacro. Enviado a la enfermeria de P2.'";
        }
        if(_clave=="p3_balcon") {
            global.nota_titulo="EL PRIMER COMPILADOR";
            global.nota_texto="A traves del suelo de vidrio del mirador se ve el monumento, en el centro del vestibulo de P1: la primera maquina de LabGit, con tres ranuras de luz roja en la base. Una placa dice: 'Todo empezo con un Hello World'.";
        }
        if(_clave=="p3_entrevista") {
            global.nota_titulo="GRABADORA / ENTREVISTA";
            global.nota_texto="'...y si el protocolo falla?'\n'Entonces se sella el edificio. Siete minutos. Despues, nadie entra ni sale.'\n'Y los empleados?'\n'Los empleados firmaron el anexo.'";
        }
        if(_clave=="p3_microfilm") {
            global.nota_titulo="MICROFILM";
            global.nota_texto="Plano antiguo del archivo: la boveda tiene una puerta oculta tras la ultima estanteria del deposito 307, en su extremo este.\n\nTachado a mano: 'clausurada por orden de direccion'.";
        }
        if(_clave=="p5_leo") {
            global.nota_titulo="DESPACHO DE LEO";
            global.nota_texto="Ranking de cafes de la semana: 1. La maquina de P1 (no). 2. El de Alan (peor). 3. El mio.\nApuesta: si el despliegue del viernes sale sin errores, Alan paga una semana entera.\n\nDebajo, con prisa: 'Me duele la cabeza desde el simulacro de las 11. Si me pongo raro, no me dejes conducir.'";
        }
        if(_clave=="p5_pizarra") {
            global.nota_titulo="PIZARRA DEL OPEN PLAN";
            global.nota_texto="Diagrama de flujo de la cerradura:\nleer tarjeta -> si tarjeta valida Y hay energia -> abrir; si no -> registrar intento.\n\nAlguien subrayo: AND (&&) exige que AMBAS condiciones sean verdaderas.";
        }
        if(_clave=="p5_recreativa") {
            global.nota_titulo="RECREATIVA";
            global.nota_texto="Una Battle City con la pantalla encendida. Record: ALAN 41200 / LEO 41150.\nNota pegada: 'Revancha el lunes. Sin trampas. - L.'";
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
            global.nota_texto="Planta tipo: nucleo en el centro del lado norte, con escalera de evacuacion y tres ascensores. Escalera de servicio en la esquina sureste de cada piso. El vestibulo de P1 tiene un lucernario sobre el monumento al Primer Compilador.\n\nA lapiz: 'llave de vigilancia P1 -> en este archivo'.";
        }
        if(_clave=="p5_ux") {
            global.nota_titulo="POST-ITS DEL MANIQUI";
            global.nota_texto="'El usuario no lee, escanea.'\n'Si el boton es rojo, nadie lo pulsa.'\n'Probar con usuarios reales ANTES de desplegar.'\n\nEste ultimo esta tachado tres veces.";
        }
        if(_clave=="p5_jefe") {
            global.nota_titulo="NOTA DEL JEFE DE DESARROLLO";
            global.nota_texto="Servidor de sistemas de P4: usuario admin, clave 'compilar'. Cambiadla despues del despliegue.\n\n(No la cambiamos.)";
        }
        if(_clave=="p5_video") {
            global.nota_titulo="VIDEOLLAMADA / 15:00";
            global.nota_texto="La imagen quedo congelada en la cara de Leo: palido, con los ojos enrojecidos. El subtitulo automatico se corto a medias:\n\n'Alan, no bajes al comedor, hay gente...'";
        }
        if(_clave=="p5_kanban") {
            global.nota_titulo="TABLERO KANBAN";
            global.nota_texto="POR HACER: pruebas de carga.\nEN CURSO: despliegue 'Proyecto R.P.D.' (prioridad: direccion).\nHECHO: 'Desactivar alertas del laboratorio P2'.\n\nAlguien anadio con rotulador rojo: ???";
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
    var _ids=["leo_credencial","p4_cinta_0001","p3_caja_b","p2_paciente_cero","dir_contrato","prof_villegas","prof_bermon","prof_duque","prof_morozco","prof_uribe","prof_tabares","prof_zapata","prof_cardona","prof_valencia","prof_aristizabal","prof_sepulveda","prof_montes","prof_aorozco","prof_palacios","sot_tec","sot_rampa","sot_garaje","p2_usabilidad","p2_observacion","p2_biobanco","p1_puertas","p1_exposicion","p1_cctv","p1_guarderia","p1_vigilante","p4_noc","p4_lucernario","p4_helpdesk","p4_sysadmin","p4_cintas","p4_montacargas","p3_rrhh","p3_balcon","p3_entrevista","p3_microfilm","p5_leo","p5_pizarra","p5_recreativa","p5_agenda","p5_director","p5_planos","p5_ux","p5_jefe","p5_video","p5_kanban","p5_aula","pas_nota","esc_nota","p4_informe","p3_guia","p3_informe","p2_nota","p1_sofia","p1_informe","dir_nota","f2_secreto_0","f2_secreto_1","f2_secreto_2","f2_secreto_3","f2_secreto_4","f2_secreto_5","diario_tecnico_1","diario_tecnico_2","diario_tecnico_3","diario_tecnico_4"],_lista=[];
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
    tlc_aviso("ALAN_OS compilo la clave COMPILA_Y_VIVE. Un mecanismo se abre en la sala de visitas de P1.");
}

if(tipo=="fantasma"){tlc_fantasma_step(id);exit;}   // 0.77: easter egg, reacciona a la cercania
if(tipo=="director" || tipo=="encuentro"){tlc_jefe_disparador_step(id);exit;}   // 0.82: jefes por cinematica, sin E
if (!tlc_simulacion() || global.oculto || !tlc_take(id,ord("E"))) exit;
switch(tipo) {
    case "secreto":tlc_f2_secret(clave);break;
    case "auto":tlc_salir_auto();break;
    case "pickup":
        if(clave=="dir_balas_ak" && !tlc_director_derrotado()){tlc_aviso("Reserva bloqueada: derrota al director.");break;}
        if(item=="momo") {
            variable_struct_set(global.recogidos,clave,true);
            tlc_aviso("Momo encontrado: "+string(tlc_momo_total())+" / 20");
            tlc_momo_revisar();tlc_sonido("recoger");instance_destroy();break;
        }
        var _ok=true;
        if(string_pos("llave_",item)==1 || string_pos("modulo_",item)==1)variable_struct_set(global.llaves,item,true);
        else switch(item) {
            case "pase_recepcion":variable_struct_set(global.llaves,"pase_recepcion",true);break;
            case "llave_parqueadero":variable_struct_set(global.llaves,"llave_parqueadero",true);break;
            case "fusible_p2":variable_struct_set(global.llaves,"fusible_p2",true);break;
            case "tarjeta_p3":variable_struct_set(global.llaves,"tarjeta_p3",true);break;
            case "libro_hackeos":variable_struct_set(global.llaves,"libro_hackeos",true);break;
            case "llaves_auto":variable_struct_set(global.llaves,"llaves_auto",true);break;
            case "credencial_leo":tlc_leo_credencial();break;
            case "linterna":global.super.linterna=true;global.super.luz=true;break;
            case "linterna_plus":global.super.linterna_plus=true;break;
            case "cuchillo":global.super.cuchillo=true;break;
            case "mapa":global.super.mapa=true;break;
            case "mp5":global.super.mp5=true;global.super.arma="mp5";global.recarga=0;break;
            case "magnum":global.super.magnum=true;global.super.arma="magnum";global.recarga=0;break;
            case "escopeta":global.super.escopeta=true;global.super.arma="escopeta";global.recarga=0;break;
            case "pistola":global.super.pistola=true;global.super.arma="pistola";global.recarga=0;break;
            default:_ok=tlc_inv_add(item,cantidad);break;
        }
        if(!_ok) {tlc_aviso(tlc_recogida_aviso(item,cantidad,false));break;}
        variable_struct_set(global.recogidos,clave,true);
        tlc_aviso(tlc_recogida_aviso(item,cantidad,true));tlc_sonido("recoger");if(tlc_f2_important(item))tlc_f2_present(item);instance_destroy();
        break;
    case "salida":
        if(requiere!="" && !tlc_llave(requiere)) {tlc_aviso(string_pos("atajo_",requiere)==1?"Cerrado por el otro lado.":"Cerrada: "+tlc_f2_key_name(requiere));break;}
        if(room==rm_direccion && tlc_llave("combate_director") && !tlc_director_derrotado()) {
            tlc_aviso("El ascensor privado esta bloqueado. No hay salida mientras el director siga en pie.");break;
        }
        if(atajo!="")variable_struct_set(global.llaves,atajo,true);
        tlc_cambiar_room(destino_room,destino_x,destino_y);break;
    case "guardar":
        global.pending_slot=0;tlc_ranuras_actualizar();global.panel="guardar";global.input_locked=true;break;
    case "escondite":
        if(tlc_visto()) {tlc_aviso("Te estan viendo. Rompe la linea de vision primero.");break;}
        global.oculto=true;global.escondite=id;global.super.luz=false;global.input_locked=true;
        tlc_aviso("Oculto. E para salir.");break;
    case "monumento":
        if(tlc_llave("monumento_activado")){tlc_aviso("El acceso de mantenimiento de la base esta abierto.");break;}
        if(tlc_monumento_faltan()=="") {
            variable_struct_set(global.llaves,"monumento_activado",true);tlc_sonido("hack_ok");
            tlc_sonido_vol("leo_grunido",0.9);   // v1.1: Leo, desde abajo
            tlc_aviso("Los tres modulos encajan. El Primer Compilador arranca y se abre el acceso de mantenimiento de su base. Desde abajo sube un grunido.");
        } else tlc_aviso("El Primer Compilador tiene tres ranuras. Faltan: "+tlc_monumento_faltan()+".");
        break;
    case "cuadro":
        // v1.1 (Piso 2): el cuadro electrico de la sala de servidores. Con el fusible vuelve la energia y su puerta se abre.
        if(tlc_llave("energia_servidores")){tlc_aviso("El cuadro zumba. La sala de servidores tiene energia.");break;}
        if(!tlc_llave("fusible_p2")){tlc_aviso("Cuadro electrico de la sala de servidores: falta un fusible. Tiene que haber uno de repuesto en el archivo general.");break;}
        variable_struct_set(global.llaves,"energia_servidores",true);tlc_sonido("hack_ok");tlc_sonido("reja_abre");   // v1.1: la reja de la jaula se desbloquea
        tlc_aviso("Pones el fusible. Los racks vuelven a la vida y, a lo lejos, la reja de la jaula se desbloquea.");
        break;
    case "baul":
        global.panel="baul";global.baul_lado=0;global.baul_cursor=0;global.input_locked=true;break;
    case "pared_secreta":
        tlc_mapa_revelar(clave);instance_destroy();break;
    case "sofa":
        global.panel="descanso";global.input_locked=true;break;
    case "ascensor":
        // 0.77: los ascensores del nucleo superior no tienen energia (cuarentena del edificio).
        tlc_sonido("error");
        tlc_aviso(tlc_llave("monumento_activado")?"La energia auxiliar no llega a los ascensores. Sigue por el acceso de mantenimiento.":"El boton no se enciende. Sin energia, los ascensores no responden: usa las escaleras.");
        break;
    case "nota":
        tlc_nota_texto(clave);
        tlc_nota_registrar(clave);
        tlc_doc_abrir();   // 0.83: documento estilo RE, desde la primera pagina
        // Camaras del NOC (P4): la primera vez, Alan ve a Leo transformarse en el sotano.
        if(clave=="p4_noc" && !tlc_cine_vista("camaras")){tlc_cine_iniciar("camaras","nota");break;}
        if(clave=="p1_cctv" && !tlc_cine_vista("camaras_lobby") && !tlc_leo_derrotado()){tlc_cine_iniciar("camaras_lobby","nota");break;}   // v1.1: Leo en la camara 17 (no si ya cayo)
        global.panel="nota";global.input_locked=true;break;
}

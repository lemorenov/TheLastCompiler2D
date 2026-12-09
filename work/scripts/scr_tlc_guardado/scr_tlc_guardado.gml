function tlc_slot_file(_slot) {return "tlc_v03_slot_"+string(_slot)+".json";}
function tlc_num(_v,_min,_max) {return is_real(_v) && _v>=_min && _v<=_max;}
function tlc_reto_valid(_r) {
    try {
        if(!is_struct(_r) || !is_string(_r.pregunta) || !is_array(_r.opciones) || !is_array(_r.errores))return false;
        var _n=array_length(_r.opciones);
        if(_n<3 || _n>4 || array_length(_r.errores)!=_n || !tlc_num(_r.correcta,1,_n))return false;
        if(floor(_r.correcta)!=_r.correcta)return false;
        for(var _i=0;_i<_n;_i++)if(!is_string(_r.opciones[_i]) || !is_string(_r.errores[_i]))return false;
        if(variable_struct_exists(_r,"acepta")) {
            if(!is_array(_r.acepta) || array_length(_r.acepta)>8)return false;
            for(var _i=0;_i<array_length(_r.acepta);_i++)if(!is_string(_r.acepta[_i]) || string_length(_r.acepta[_i])>96)return false;
        }
        if(variable_struct_exists(_r,"pista") && !is_string(_r.pista))return false;
        if(variable_struct_exists(_r,"intentos") && !tlc_num(_r.intentos,0,100000))return false;
        if(variable_struct_exists(_r,"modo")) {
            if(_r.modo!="seleccion" && _r.modo!="orden" && _r.modo!="terminal")return false;
            if(!variable_struct_exists(_r,"tema") || !is_string(_r.tema))return false;
            if(_r.modo!="seleccion") {
                if(!is_string(_r.solucion)||!is_string(_r.explicacion))return false;
                if(string_length(_r.solucion)<1 || string_length(_r.solucion)>96)return false;
                if(_r.modo=="orden") {
                    if(string_length(_r.solucion)!=_n)return false;
                    for(var _j=1;_j<=_n;_j++)if(string_pos(string(_j),_r.solucion)==0)return false;
                }
            }
        }
        return true;
    }catch(_err){return false;}
}
function tlc_boolmap(_m) {
    if(!is_struct(_m))return false;
    var _keys=variable_struct_get_names(_m);
    if(array_length(_keys)>500)return false;
    for(var _i=0;_i<array_length(_keys);_i++)if(!is_bool(variable_struct_get(_m,_keys[_i])))return false;
    return true;
}
function tlc_save_valid(_d) {
    try {
        // Version 4: mapa v2, baul y zonas visitadas. Las partidas 0.57.x no son compatibles.
        if(!is_struct(_d) || !is_real(_d.version) || _d.version!=4 || !is_string(_d.room) || !tlc_sala_guardado_valida(_d.room))return false;
        var _tam=tlc_mapa_tam(_d.room);if(!tlc_num(_d.x,8,_tam[0]-8) || !tlc_num(_d.y,21,_tam[1]-1))return false;
        var _s=_d.super;
        if(!is_struct(_s) || _s.maxima!=100 || !tlc_num(_s.vida,1,100)
            || !tlc_num(_s.bateria,0,100) || !tlc_num(_s.cargador,0,8)
            || !tlc_num(_s.dificultad,0,3) || floor(_s.dificultad)!=_s.dificultad)return false;
        // 0.73: semestre opcional (las partidas anteriores no lo tienen y se cargan como semestre 9).
        if(variable_struct_exists(_s,"semestre") && (!tlc_num(_s.semestre,1,9) || floor(_s.semestre)!=_s.semestre))return false;
        if(!is_bool(_s.linterna)||!is_bool(_s.luz)||!is_bool(_s.mapa)||!is_bool(_s.cuchillo)||!is_bool(_s.pistola))return false;
        if(floor(_s.cargador)!=_s.cargador)return false;
        if(_s.arma!="ninguna" && _s.arma!="cuchillo" && _s.arma!="pistola" && _s.arma!="escopeta" && _s.arma!="mp5" && _s.arma!="magnum" && _s.arma!="ak")return false;
        if(_s.arma=="pistola" && !_s.pistola)return false;
        var _has_shot=variable_struct_exists(_s,"escopeta"),_has_ammo=variable_struct_exists(_s,"cartuchos_cargados");
        if(_has_shot!=_has_ammo)return false;
        if(_has_shot) {
            if(!is_bool(_s.escopeta)||!tlc_num(_s.cartuchos_cargados,0,5)||floor(_s.cartuchos_cargados)!=_s.cartuchos_cargados)return false;
            if(!_s.escopeta && _s.cartuchos_cargados!=0)return false;
        }
        if(_s.arma=="escopeta" && (!_has_shot || !_s.escopeta))return false;
        var _armas_nuevas=["mp5","magnum","ak"],_campos=["cargador_mp5","cargador_magnum","cargador_ak"],_maximos=[24,6,30];
        for(var _a=0;_a<3;_a++) {
            var _has=variable_struct_exists(_s,_armas_nuevas[_a]),_ammo=variable_struct_exists(_s,_campos[_a]);
            if(_has!=_ammo)return false;
            if(_has) {
                var _own=variable_struct_get(_s,_armas_nuevas[_a]),_loaded=variable_struct_get(_s,_campos[_a]);
                if(!is_bool(_own)||!tlc_num(_loaded,0,_maximos[_a])||floor(_loaded)!=_loaded)return false;
                if(!_own && _loaded!=0)return false;
                if(_s.arma==_armas_nuevas[_a] && !_own)return false;
            } else if(_s.arma==_armas_nuevas[_a])return false;
        }
        if(!is_array(_s.inv) || array_length(_s.inv)!=12)return false;
        for(var _i=0;_i<12;_i++) {
            var _v=_s.inv[_i];if(is_undefined(_v))continue;
            if(!is_struct(_v))return false;
            if(!tlc_save_item_valido(_v.item))return false;
            if(!tlc_num(_v.n,1,tlc_item_limite(_v.item)) || floor(_v.n)!=_v.n)return false;
        }
        if(!is_array(_d.baul) || array_length(_d.baul)!=24)return false;
        for(var _i=0;_i<24;_i++) {
            var _v=_d.baul[_i];if(is_undefined(_v))continue;
            if(!is_struct(_v) || !tlc_save_item_valido(_v.item) || !tlc_num(_v.n,1,99) || floor(_v.n)!=_v.n)return false;
        }
        if(!tlc_boolmap(_d.zonas))return false;
        // 0.76: registro de repaso (opcional en partidas anteriores).
        if(variable_struct_exists(_d,"registro")) {
            if(!is_array(_d.registro) || array_length(_d.registro)>60)return false;
            for(var _i=0;_i<array_length(_d.registro);_i++) {
                var _e=_d.registro[_i];
                if(!is_struct(_e) || !is_string(_e.t) || !is_string(_e.p) || !is_string(_e.s) || !is_string(_e.e))return false;
            }
        }
        if(!tlc_boolmap(_d.llaves)||!tlc_boolmap(_d.recogidos)||!tlc_boolmap(_d.visitados))return false;
        if(!is_struct(_d.puertas)||!is_struct(_d.contenedores)||!is_struct(_d.enemigos))return false;
        var _keys=variable_struct_get_names(_d.puertas);
        if(array_length(_keys)>500)return false;
        for(var _i=0;_i<array_length(_keys);_i++) {
            var _v=variable_struct_get(_d.puertas,_keys[_i]);
            if(!is_struct(_v)||!is_bool(_v.abierta)||!is_bool(_v.desbloqueada))return false;
            if(variable_struct_exists(_v,"reto")) {if(!tlc_reto_valid(_v.reto))return false;}
            // Electronicas existentes siempre necesitan reto al reconstruirse.
            if(string_pos("obj_puerta_electronica",_keys[_i])>0 && !variable_struct_exists(_v,"reto"))return false;
        }
        _keys=variable_struct_get_names(_d.contenedores);
        if(array_length(_keys)>500)return false;
        for(var _i=0;_i<array_length(_keys);_i++) {
            var _v=variable_struct_get(_d.contenedores,_keys[_i]);
            if(!is_struct(_v)||!is_bool(_v.saqueado)||!is_bool(_v.desbloqueado)||!tlc_reto_valid(_v.reto))return false;
        }
        _keys=variable_struct_get_names(_d.enemigos);
        if(array_length(_keys)>100)return false;
        for(var _i=0;_i<array_length(_keys);_i++) {
            var _v=variable_struct_get(_d.enemigos,_keys[_i]);
            if(!is_struct(_v)||!is_string(_v.room)||!tlc_num(_v.vida,0,_keys[_i]=="director_boss"?600:(_keys[_i]=="leo_boss"?400:100)))return false;
            // v1.1: si el mapa cambio de tamano, un infectado guardado fuera vuelve a su sitio (tlc_spawn_enemy);
            // la partida no se pierde por eso. Solo se exige que la posicion sea un numero.
            if(!tlc_num(_v.x,-100000,100000)||!tlc_num(_v.y,-100000,100000))return false;
            if(_keys[_i]=="director_boss" && _v.room!="rm_direccion")return false;
            if(_keys[_i]=="leo_boss" && _v.room!="rm_sotano")return false;
            if(_v.room!="rm_direccion" && !tlc_mapa_es_nombre(_v.room))return false;   // v1.1: solo salas del mapa v2
        }
        if(floor(_d.ultimo)!=_d.ultimo)return false;
        if(!tlc_num(_d.ultimo,-1,17))return false;
        // 0.64: bolsa por materia y nivel ({"bd_2":[0,3]}); las partidas anteriores guardaban un arreglo.
        if(is_array(_d.bolsa)) {
            if(array_length(_d.bolsa)>18)return false;
            for(var _i=0;_i<array_length(_d.bolsa);_i++) {
                if(!tlc_num(_d.bolsa[_i],0,17)||floor(_d.bolsa[_i])!=_d.bolsa[_i])return false;
                for(var _j=0;_j<_i;_j++)if(_d.bolsa[_j]==_d.bolsa[_i])return false;
            }
        } else if(is_struct(_d.bolsa)) {
            var _claves=variable_struct_get_names(_d.bolsa);
            if(array_length(_claves)>120)return false;   // 0.73: 23 materias x 4 niveles
            for(var _k=0;_k<array_length(_claves);_k++) {
                var _b=variable_struct_get(_d.bolsa,_claves[_k]);
                if(!is_array(_b)||array_length(_b)>5)return false;
                for(var _i=0;_i<array_length(_b);_i++) {
                    if(!tlc_num(_b[_i],0,4)||floor(_b[_i])!=_b[_i])return false;
                    for(var _j=0;_j<_i;_j++)if(_b[_j]==_b[_i])return false;
                }
            }
        } else return false;
        return true;
    }catch(_err){return false;}
}
// json_parse puede devolver pointer_null por cada null de JSON. Las casillas
// vacias de la mochila se escriben como null y deben volver como undefined.
function tlc_save_item_valido(_item) {
    return _item=="cura" || _item=="botiquin" || _item=="balas" || _item=="bateria" || _item=="cartuchos"
        || _item=="balas_mp5" || _item=="balas_magnum" || _item=="balas_ak" || _item=="disco" || _item=="kit_puenteo";
}
/// v1.1 (consolidacion): nombre nuevo de una room de la torre antigua de 5 pisos (tools/consolidar_torre.py).
function tlc_save_room_nueva(_n) {
    switch(_n) {
        case "rm_p5":return "rm_piso3";case "rm_p5_s1":return "rm_piso3_segura";
        case "rm_p4":return "rm_piso2";case "rm_p4_s2":return "rm_piso2_segura";
        case "rm_p3":return "rm_piso1";case "rm_p2_s3":return "rm_piso1_segura";
        case "rm_p1":return "rm_lobby";case "rm_sotano_s4":return "rm_sotano_segura";
    }
    return _n;
}
/// Claves "room:..." (puertas, contenedores, zonas) con el nombre nuevo de la room.
function tlc_save_claves_migrar(_s) {
    if(!is_struct(_s))return;
    var _k=variable_struct_get_names(_s);
    for(var _i=0;_i<array_length(_k);_i++) {
        var _p=string_pos(":",_k[_i]);if(_p<=0)continue;
        var _r=string_copy(_k[_i],1,_p-1),_n=tlc_save_room_nueva(_r);
        if(_n==_r)continue;
        variable_struct_set(_s,_n+string_delete(_k[_i],1,_p-1),variable_struct_get(_s,_k[_i]));
        variable_struct_remove(_s,_k[_i]);
    }
}
/// Las partidas guardadas antes de renombrar las rooms se cargan con los nombres nuevos.
function tlc_save_migrar(_d) {
    if(variable_struct_exists(_d,"room") && is_string(_d.room))_d.room=tlc_save_room_nueva(_d.room);
    if(variable_struct_exists(_d,"visitados") && is_struct(_d.visitados)) {
        var _k=variable_struct_get_names(_d.visitados);
        for(var _i=0;_i<array_length(_k);_i++) {
            var _n=tlc_save_room_nueva(_k[_i]);if(_n==_k[_i])continue;
            variable_struct_set(_d.visitados,_n,variable_struct_get(_d.visitados,_k[_i]));variable_struct_remove(_d.visitados,_k[_i]);
        }
    }
    if(variable_struct_exists(_d,"enemigos") && is_struct(_d.enemigos)) {
        var _k=variable_struct_get_names(_d.enemigos);
        for(var _i=0;_i<array_length(_k);_i++) {
            var _v=variable_struct_get(_d.enemigos,_k[_i]);
            if(is_struct(_v) && variable_struct_exists(_v,"room") && is_string(_v.room)) {
                _v.room=tlc_save_room_nueva(_v.room);
                // Los infectados de un piso que ya no existe (el P2 antiguo, rm_p2) se olvidan: si no, la partida
                // entera se rechazaria al cargar.
                if(_v.room!="rm_direccion" && !tlc_mapa_es_nombre(_v.room))variable_struct_remove(_d.enemigos,_k[_i]);
            }
        }
    }
    if(variable_struct_exists(_d,"puertas"))tlc_save_claves_migrar(_d.puertas);
    if(variable_struct_exists(_d,"contenedores"))tlc_save_claves_migrar(_d.contenedores);
    if(variable_struct_exists(_d,"zonas"))tlc_save_claves_migrar(_d.zonas);
}
function tlc_save_normalizar(_d) {
    if(!is_struct(_d))return;
    tlc_save_migrar(_d);   // v1.1: nombres de rooms de la torre antigua
    if(variable_struct_exists(_d,"baul") && is_array(_d.baul))
        for(var _i=0;_i<array_length(_d.baul);_i++)if(is_ptr(_d.baul[_i]))_d.baul[_i]=undefined;
    if(!variable_struct_exists(_d,"super") || !is_struct(_d.super))return;
    // v1.1: las partidas anteriores al rango empiezan con el tiempo y los guardados a cero.
    if(!variable_struct_exists(_d.super,"tiempo") || !is_real(_d.super.tiempo))_d.super.tiempo=0;
    if(!variable_struct_exists(_d.super,"guardados") || !is_real(_d.super.guardados))_d.super.guardados=0;
    if(!variable_struct_exists(_d.super,"inv") || !is_array(_d.super.inv))return;
    for(var _i=0;_i<array_length(_d.super.inv);_i++)if(is_ptr(_d.super.inv[_i]))_d.super.inv[_i]=undefined;
}
function tlc_read_save(_file) {
    if(!file_exists(_file))return undefined;
    var _handle=-1;
    try {
        _handle=file_text_open_read(_file);
        if(_handle<0)return undefined;
        var _text="";
        while(!file_text_eof(_handle)) {
            _text+=file_text_read_string(_handle);file_text_readln(_handle);
            if(string_length(_text)>1000000) {file_text_close(_handle);return undefined;}
        }
        file_text_close(_handle);_handle=-1;
        var _data=json_parse(_text);
        tlc_save_normalizar(_data);
        return tlc_save_valid(_data)?_data:undefined;
    }catch(_err){if(_handle>=0)file_text_close(_handle);return undefined;}
}
function tlc_guardar(_slot) {
    if(_slot<1||_slot>3)return false;
    var _a=instance_find(obj_alan,0);
    if(!instance_exists(_a)||!tlc_seguro(_a.x,_a.y)||global.muerto)return false;
    // Dificil y Profesional: cada guardado consume un disco de respaldo (se devuelve si falla).
    var _disco=global.super.dificultad>=2;
    if(_disco) {
        if(tlc_inv_count("disco")<1){tlc_aviso("Necesitas un disco de respaldo para guardar en esta dificultad.");return false;}
        tlc_inv_take("disco",1);
    }
    tlc_snapshot_enemies();
    global.super.guardados++;   // v1.1: cuenta para el rango (se deshace si el guardado falla)
    var _data={version:4,marca:date_current_datetime(),fecha:string_copy(date_datetime_string(date_current_datetime()),1,64),room:room_get_name(room),x:_a.x,y:_a.y,super:global.super,
        puertas:global.estado_puertas,contenedores:global.estado_contenedores,llaves:global.llaves,
        recogidos:global.recogidos,enemigos:global.enemigos,visitados:global.visitados,
        bolsa:global.hack_bolsa,ultimo:global.hack_ultimo,baul:global.baul,zonas:global.zonas_vistas,
        registro:variable_global_exists("hack_registro")?global.hack_registro:[]};
    if(!tlc_save_valid(_data)){global.super.guardados--;if(_disco)tlc_inv_add("disco",1);tlc_aviso("Estado no valido; no se modifico la ranura.");return false;}
    var _file=tlc_slot_file(_slot),_tmp=_file+".tmp",_bak=_file+".bak",_h=-1;
    try {
        _h=file_text_open_write(_tmp);
        if(_h<0)throw "No se pudo abrir el temporal";
        file_text_write_string(_h,json_stringify(_data));file_text_close(_h);_h=-1;
        if(is_undefined(tlc_read_save(_tmp)))throw "El temporal no paso la validacion";
        if(file_exists(_file)) {
            if(is_undefined(tlc_read_save(_file))) {
                // Do not rotate corrupt primary data over a valid recovery copy.
                file_delete(_file);
            } else {
                if(file_exists(_bak))file_delete(_bak);
                if(!file_rename(_file,_bak))throw "No se pudo conservar el guardado anterior";
            }
        }
        if(!file_rename(_tmp,_file)) {
            if(file_exists(_bak))file_rename(_bak,_file);
            throw "No se pudo instalar el guardado";
        }
        global.ultima_ranura=_slot;tlc_aviso("Partida guardada en ranura "+string(_slot));tlc_sonido("guardado");tlc_momo_revisar();return true;
    }catch(_err){if(_h>=0)file_text_close(_h);global.super.guardados--;if(_disco)tlc_inv_add("disco",1);tlc_aviso("No se pudo guardar; revisa el espacio y permisos.");return false;}
}
function tlc_cargar(_slot) {
    if(_slot<1||_slot>3)return false;
    var _file=tlc_slot_file(_slot),_d=tlc_read_save(_file),_backup=false;
    if(is_undefined(_d)){_d=tlc_read_save(_file+".bak");_backup=true;}
    if(is_undefined(_d)){tlc_aviso("Ranura vacia, incompatible o corrupta.");return false;}
    // No mutar la sesion actual hasta terminar la validacion completa.
    tlc_super_reset();
    if(!variable_struct_exists(_d.super,"escopeta")){_d.super.escopeta=false;_d.super.cartuchos_cargados=0;}
    if(!variable_struct_exists(_d.super,"mp5")){_d.super.mp5=false;_d.super.cargador_mp5=0;}
    if(!variable_struct_exists(_d.super,"magnum")){_d.super.magnum=false;_d.super.cargador_magnum=0;}
    if(!variable_struct_exists(_d.super,"ak")){_d.super.ak=false;_d.super.cargador_ak=0;}
    if(!variable_struct_exists(_d.super,"linterna_plus"))_d.super.linterna_plus=false;
    if(!variable_struct_exists(_d.super,"semestre"))_d.super.semestre=9;
    _d.super.ninguna=true;   // 0.75: "sin arma" siempre esta disponible
    global.super=_d.super;global.estado_puertas=_d.puertas;global.estado_contenedores=_d.contenedores;
    global.llaves=_d.llaves;global.recogidos=_d.recogidos;global.enemigos=_d.enemigos;
    global.visitados=_d.visitados;global.hack_bolsa=_d.bolsa;global.hack_ultimo=_d.ultimo;
    global.baul=_d.baul;global.zonas_vistas=_d.zonas;
    global.hack_registro=variable_struct_exists(_d,"registro")?_d.registro:[];
    global.destino={x:_d.x,y:_d.y};global.ultima_ranura=_slot;
    global.ui_owner=noone;global.terminal_portatil_abierta=false;global.popup_objeto_activo=false;
    global.pausa=false;global.menu="juego";global.input_locked=true;global.entrada_usada=true;global.cambio_room=true;
    room_goto(asset_get_index(_d.room));
    tlc_momo_revisar();
    if(_backup)tlc_aviso("Recuperada la copia anterior de la ranura.");
    return true;
}
/// v1.1: lugar legible del guardado ("Garita del parqueadero", "Sala segura / Piso 2") en vez del codigo del piso.
function tlc_ranura_lugar(_room,_piso) {
    if(_room=="rm_sotano_segura")return "Garita del parqueadero";
    switch(_piso) {
        case "P3":return "Sala segura / Piso 3";
        case "P2":return "Sala segura / Piso 2";
        case "P1":return "Sala segura / Piso 1";
        case "PB":return "Lobby";
        case "S1":return "Sotano";
    }
    return "Sala segura / "+_piso;
}
function tlc_ranura_info(_slot) {
    var _file=tlc_slot_file(_slot),_d=tlc_read_save(_file),_estado="principal";
    if(is_undefined(_d)){_d=tlc_read_save(_file+".bak");_estado="copia";}
    if(is_undefined(_d)) {
        var _existe=file_exists(_file)||file_exists(_file+".bak");
        return {estado:_existe?"invalida":"vacia",titulo:_existe?"NO RECUPERABLE":"VACIA",
            detalle:_existe?"Archivo incompatible o danado; no se puede cargar.":"Sin partida guardada.",cargable:false};
    }
    var _dificultades=["Facil","Normal","Dificil","Profesional"];
    var _lugar=tlc_ranura_lugar(_d.room,tlc_mapa_get(_d.room).piso);
    var _fecha="Sin fecha (partida anterior)";
    if(variable_struct_exists(_d,"fecha") && is_string(_d.fecha)) {
        _fecha=string_copy(_d.fecha,1,38);
        _fecha=string_replace_all(string_replace_all(string_replace_all(_fecha,"\n"," "),"\r"," "),"#"," ");
    }
    var _momo=0;
    for(var _i=1;_i<=20;_i++) {
        var _key="momo_"+(_i<10?"0":"")+string(_i);
        if(variable_struct_exists(_d.recogidos,_key) && variable_struct_get(_d.recogidos,_key)==true)_momo++;
    }
    // Marca numerica (0.66) para Continuar; las partidas anteriores cuentan como las mas antiguas.
    var _marca=(variable_struct_exists(_d,"marca") && is_real(_d.marca))?_d.marca:0;
    return {estado:_estado,cargable:true,marca:_marca,
        titulo:(_estado=="copia"?"COPIA | ":"")+_lugar+" | "+_dificultades[_d.super.dificultad]+(variable_struct_exists(_d.super,"semestre")?" | Sem. "+string(_d.super.semestre):"")+" | Salud "+string(_d.super.vida),
        detalle:_fecha+" | Momo "+string(_momo)+"/20"};
}
function tlc_ranuras_actualizar() {
    // Only on entering the UI or explicit refresh, never in Draw.
    global.ranuras_info=[tlc_ranura_info(1),tlc_ranura_info(2),tlc_ranura_info(3)];
}
function tlc_ranuras_input() {
    for(var _i=1;_i<=3;_i++)if(keyboard_check_pressed(ord(string(_i))))global.pending_slot=_i;
    if(keyboard_check_pressed(ord("R")))tlc_ranuras_actualizar();
    // Ratón (v1.1): un clic elige la ranura; otro clic en la misma la confirma (como ENTER). La caja es la que
    // dibujó tlc_ranuras_draw en el fotograma anterior.
    var _confirma=false;
    if(variable_global_exists("ranuras_caja") && tlc_raton_clic()) {
        var _c=global.ranuras_caja,_f=tlc_raton_fila(_c.x,_c.y,_c.x+_c.w,51,45,3);
        if(_f>=0) {
            if(global.pending_slot==_f+1)_confirma=true;
            global.pending_slot=_f+1;
        }
    }
    return (keyboard_check_pressed(vk_enter) || _confirma) && global.pending_slot>0;
}
function tlc_ranuras_draw(_x,_y,_w) {
    global.ranuras_caja={x:_x,y:_y,w:_w};   // para el ratón (tlc_ranuras_input)
    draw_set_halign(fa_left);draw_set_valign(fa_top);
    if(!variable_global_exists("ranuras_info"))return;
    for(var _i=0;_i<3;_i++) {
        var _r=global.ranuras_info[_i],_yy=_y+_i*51;
        draw_set_color(make_color_rgb(25,40,42));draw_rectangle(_x,_yy,_x+_w,_yy+45,false);
        draw_set_color(global.pending_slot==_i+1?c_lime:c_gray);draw_rectangle(_x,_yy,_x+_w,_yy+45,true);
        draw_set_color(_r.estado=="copia"?c_yellow:(_r.cargable?c_white:c_gray));
        draw_text(_x+9,_yy+5,string(_i+1)+" - "+_r.titulo);
        draw_set_color(c_silver);draw_text(_x+9,_yy+24,_r.detalle);
    }
    draw_set_color(c_white);
}

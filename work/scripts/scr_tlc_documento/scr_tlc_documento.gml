// ========================================
// THE LAST COMPILER 2D
// scr_tlc_documento — documentos estilo survival horror clasico (0.83)
// Cada nota se lee sobre su soporte (hoja, cuaderno, post-it, ficha, pantalla, placa, grabadora, movil,
// pizarra, diario o expediente; sprite spr_tlc_documento de tools/generar_documentos.py), por paginas.
// Soporte, autor, fecha y sangre de cada nota: tlc_doc_meta (scr_tlc_documentos_datos). Textos: tlc_nota_texto.
// ========================================

/// Parte _texto en lineas que caben en _ancho px a escala _esc. Respeta saltos de linea y sangrias.
function tlc_doc_lineas(_texto,_ancho,_esc) {
    var _r=[],_resto=_texto+"\n";
    while(string_length(_resto)>0) {
        var _p=string_pos("\n",_resto);
        var _par=string_copy(_resto,1,_p-1);
        _resto=string_delete(_resto,1,_p);
        if(_par==""){array_push(_r,"");continue;}
        var _sangria=0;
        while(_sangria<string_length(_par) && string_char_at(_par,_sangria+1)==" ")_sangria++;
        _par=string_delete(_par,1,_sangria)+" ";
        var _linea=string_repeat(" ",_sangria),_vacia=true;
        while(string_length(_par)>0) {
            var _q=string_pos(" ",_par);
            var _w=string_copy(_par,1,_q-1);
            _par=string_delete(_par,1,_q);
            var _t=_vacia?_linea+_w:_linea+" "+_w;
            if(!_vacia && string_width(_t)*_esc>_ancho){array_push(_r,_linea);_linea=_w;}
            else _linea=_t;
            _vacia=false;
        }
        array_push(_r,_linea);
    }
    return _r;
}
/// Texto completo de un documento: fecha arriba y firma abajo (si la nota las tiene).
function tlc_doc_componer(_meta,_texto) {
    var _t=_texto;
    if(_meta[2]!="")_t=_meta[2]+"\n\n"+_t;
    if(_meta[1]!="")_t+="\n\n- "+_meta[1];
    return _t;
}
/// Paginacion del documento (cacheada mientras no cambie): {lineas, pp (lineas por pagina), total, m, s}.
function tlc_doc_paginas(_clave,_texto) {
    var _m=tlc_doc_meta(_clave),_s=tlc_doc_soporte(_m[0]),_t=tlc_doc_componer(_m,_texto);
    if(variable_global_exists("doc_cache") && is_struct(global.doc_cache) && global.doc_cache.k==_clave && global.doc_cache.t==_t)return global.doc_cache;
    var _l=tlc_doc_lineas(_t,_s[3],_s[9]),_pp=max(1,floor(_s[4]/_s[8]));
    global.doc_cache={k:_clave,t:_t,lineas:_l,pp:_pp,total:max(1,ceil(array_length(_l)/_pp)),m:_m,s:_s};
    return global.doc_cache;
}
/// Al abrir un documento (E sobre una nota, un expediente secreto...): primera pagina y sonido segun el soporte.
function tlc_doc_abrir() {
    if(!variable_global_exists("nota_clave"))global.nota_clave="";
    global.nota_volver="";   // al abrir desde el diario, quien llama lo cambia despues
    global.nota_pagina=0;
    var _s=tlc_doc_meta(global.nota_clave)[0];
    tlc_sonido(_s=="pantalla" || _s=="movil"?"pitido":(_s=="examen" || _s=="placa"?"":"papel"));
}
/// Cierra el documento y vuelve a donde se abrio (el juego o el diario J > NOTAS).
function tlc_doc_cerrar() {
    global.panel=variable_global_exists("nota_volver")?global.nota_volver:"";
    global.nota_volver="";global.nota_pagina=0;
}
/// Entrada del panel "nota": D / derecha / ENTER pasan pagina (ENTER en la ultima cierra); A / izquierda vuelven; ESC cierra.
function tlc_doc_input() {
    // Ratón (v1.1): clic derecho cierra; clic en la mitad izquierda de la pantalla vuelve una página; en la
    // derecha, la siguiente (o cierra en la última, como ENTER).
    if(keyboard_check_pressed(vk_escape) || tlc_raton_atras()){tlc_doc_cerrar();return;}
    var _tot=tlc_doc_paginas(global.nota_clave,global.nota_texto).total;
    var _clic_izq=tlc_raton_clic() && tlc_raton_x()<200 && global.nota_pagina>0;
    var _sig=keyboard_check_pressed(vk_right) || keyboard_check_pressed(ord("D"));
    var _ok=keyboard_check_pressed(vk_enter) || keyboard_check_pressed(vk_space) || (tlc_raton_clic() && !_clic_izq);
    if(_sig || _ok) {
        if(global.nota_pagina<_tot-1){global.nota_pagina++;tlc_sonido("pagina");}
        else if(_ok)tlc_doc_cerrar();
    }
    if((keyboard_check_pressed(vk_left) || keyboard_check_pressed(ord("A")) || _clic_izq) && global.nota_pagina>0){global.nota_pagina--;tlc_sonido("pagina");}
}
/// Dibuja el documento con su soporte en (_gx, _gy) (esquina del sprite de 320 x 272). Devuelve el total de paginas.
function tlc_doc_draw(_gx,_gy,_clave,_texto,_pagina) {
    var _c=tlc_doc_paginas(_clave,_texto),_s=_c.s,_m=_c.m;
    _pagina=clamp(_pagina,0,_c.total-1);
    if(_s[0]>=0)draw_sprite(spr_tlc_documento,_s[0],_gx,_gy);
    else {   // examen: lo que Alan observa, sin soporte
        draw_set_alpha(0.7);draw_set_color(c_black);draw_rectangle(_gx+50,_gy+84,_gx+270,_gy+228,false);draw_set_alpha(1);
        draw_set_color(make_color_rgb(150,30,26));draw_line(_gx+50,_gy+84,_gx+270,_gy+84);
    }
    if(_m[3]>0)draw_sprite(spr_tlc_documento,tlc_doc_sangre_frame(_m[3]),_gx,_gy);
    var _col=make_color_rgb(_s[5],_s[6],_s[7]),_h=0;
    for(var _i=1;_i<=string_length(_clave);_i++)_h+=ord(string_char_at(_clave,_i));
    draw_set_halign(fa_left);draw_set_valign(fa_top);
    var _ini=_pagina*_c.pp,_fin=min(array_length(_c.lineas),_ini+_c.pp);
    for(var _i=_ini;_i<_fin;_i++) {
        var _x=_gx+_s[1],_y=_gy+_s[2]+(_i-_ini)*_s[8],_ang=0,_l=_c.lineas[_i];
        if(_s[10]){_x+=((_i*7+_h) mod 3)-1;_ang=(((_i*13+_h) mod 5)-2)*0.35;}   // a mano: renglones algo torcidos
        if(_m[0]=="placa"){draw_set_color(make_color_rgb(196,200,202));draw_text_transformed(_x+1,_y+1,_l,_s[9],_s[9],0);}   // grabado
        if(_s[11]) {   // pantalla: resplandor y leve parpadeo
            draw_set_alpha(0.22);draw_set_color(_col);draw_text_transformed(_x+1,_y,_l,_s[9],_s[9],0);
            draw_set_alpha(0.9+0.1*sin(current_time/90+_i));
        }
        draw_set_color(_col);draw_text_transformed(_x,_y,_l,_s[9],_s[9],_ang);
        draw_set_alpha(1);
    }
    if(_s[11] && _pagina==_c.total-1 && _fin>_ini && ((current_time div 500) mod 2)==0) {   // cursor
        var _cx=_gx+_s[1]+string_width(_c.lineas[_fin-1])*_s[9]+3,_cy=_gy+_s[2]+(_fin-1-_ini)*_s[8];
        draw_set_color(_col);draw_rectangle(_cx,_cy+2,_cx+5,_cy+10,false);
    }
    draw_set_color(c_white);
    return _c.total;
}
/// Panel "nota" a pantalla completa: fondo oscuro, titulo arriba, documento y pie con las paginas.
function tlc_doc_panel_draw() {
    if(!variable_global_exists("nota_clave"))global.nota_clave="";
    if(!variable_global_exists("nota_pagina"))global.nota_pagina=0;
    draw_set_alpha(0.9);draw_set_color(make_color_rgb(4,5,6));draw_rectangle(0,0,640,360,false);draw_set_alpha(1);
    var _total=tlc_doc_draw(160,36,global.nota_clave,global.nota_texto,global.nota_pagina);
    draw_set_halign(fa_center);draw_set_valign(fa_top);
    draw_set_color(make_color_rgb(225,214,170));draw_text(320,10,global.nota_titulo);
    var _w=string_width(global.nota_titulo)/2;
    draw_set_color(make_color_rgb(150,30,26));draw_line(320-_w,27,320+_w,27);
    draw_set_color(make_color_rgb(150,146,136));
    var _pie=(_total>1?"A <    pagina "+string(global.nota_pagina+1)+" / "+string(_total)+"    > D  (o clic a un lado)      ":"Clic o ENTER: cerrar    ")+"ESC o clic derecho: cerrar";
    draw_text_transformed(320,326,_pie,0.8,0.8,0);
    draw_set_halign(fa_left);draw_set_color(c_white);
}

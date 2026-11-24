/// v1.1: la tormenta. Lluvia todo el tiempo, truenos de vez en cuando y relampagos.
/// - Dentro del edificio la lluvia suena apagada (tras los ventanales): snd_tlc_lluvia_dentro.
/// - Al aire libre (zonas con suelo "exterior", como la terraza) suena tal cual: snd_tlc_lluvia_fuera.
/// - Las salas seguras (sin ventanas) la oyen menos y bajo tierra (sotano) casi nada, sin relampagos.
/// La llama tlc_audio_step (scr_tlc_audio); el destello lo dibuja obj_tlc_luz con tlc_lluvia_destello.

function tlc_lluvia_init() {
    if(variable_global_exists("lluvia"))return;
    global.lluvia={dentro:-1,fuera:-1,nd:0,nf:0,espera:60*irandom_range(10,20),flash:0,flash2:0,cola:[],al_aire:false};
}
/// Alan esta al aire libre: en una zona del mapa con suelo "exterior".
function tlc_lluvia_al_aire(_a) {
    if(!tlc_mapa_activo() || !instance_exists(_a))return false;
    var _z=tlc_mapa_zona_en(global.mapa_actual,_a.x,_a.y);
    return !is_undefined(_z) && _z[6]=="exterior";
}
/// Cuanto de la tormenta llega a esta sala (1 en los pisos con ventanas).
function tlc_lluvia_filtro() {
    if(!tlc_mapa_activo())return 1;
    var _d=global.mapa_actual;
    if(_d.segura)return 0.55;
    if(_d.piso=="S1" || (variable_struct_exists(_d,"bajo_tierra") && _d.bajo_tierra))return 0.3;
    return 1;
}
/// Mantiene un bucle sonando al volumen pedido; lo para cuando ya no se oye.
function tlc_lluvia_voz(_voz,_snd,_nivel) {
    if(_nivel<0.002) {
        if(_voz!=-1)audio_stop_sound(_voz);
        return -1;
    }
    if(_voz==-1 || !audio_is_playing(_voz))return audio_play_sound(_snd,0,true,_nivel);
    audio_sound_gain(_voz,_nivel,0);
    return _voz;
}
function tlc_lluvia_step() {
    tlc_lluvia_init();
    var _l=global.lluvia,_g=tlc_audio_ganancia(true);
    var _juego=global.menu=="juego" && !global.muerto && room!=rm_prologo && room!=rm_final;
    var _titulo=room==rm_inicio;
    var _a=instance_find(obj_alan,0);
    var _td=0,_tf=0,_filtro=tlc_lluvia_filtro();
    _l.al_aire=false;
    if(_titulo)_tf=0.3;   // la torre bajo la lluvia, en la pantalla de titulo
    else if(_juego) {
        _l.al_aire=tlc_lluvia_al_aire(_a);
        if(_l.al_aire)_tf=0.85;else _td=0.7*_filtro;
    }
    // Fundido entre dentro y fuera (al cruzar la puerta de la terraza).
    _l.nd=lerp(_l.nd,_td*_g,0.04);_l.nf=lerp(_l.nf,_tf*_g,0.04);
    _l.dentro=tlc_lluvia_voz(_l.dentro,snd_tlc_lluvia_dentro,_l.nd);
    _l.fuera=tlc_lluvia_voz(_l.fuera,snd_tlc_lluvia_fuera,_l.nf);
    // Relampago: un destello que se apaga solo y, a veces, un segundo parpadeo.
    _l.flash=max(0,_l.flash-0.05);
    if(_l.flash2>0){_l.flash2--;if(_l.flash2==0)_l.flash=max(_l.flash,0.75);}
    if(!_juego || global.pausa)return;
    // Truenos pendientes (el sonido llega despues que la luz).
    for(var _i=array_length(_l.cola)-1;_i>=0;_i--) {
        var _c=_l.cola[_i];_c.t--;
        if(_c.t<=0){tlc_sonido_vol(_c.s,_c.v);array_delete(_l.cola,_i,1);}
    }
    _l.espera--;
    if(_l.espera>0)return;
    _l.espera=60*irandom_range(20,50);
    var _ventanas=_filtro>0.5;   // en el sotano no se ve el relampago
    var _k=_l.al_aire?1:0.75*_filtro;
    if(random(1)<0.35) {
        // Rayo cercano: destello fuerte y el chasquido casi a la vez.
        if(_ventanas){_l.flash=1;_l.flash2=7;}
        array_push(_l.cola,{t:irandom_range(8,30),s:"trueno_cerca",v:0.95*_k});
    } else {
        if(_ventanas && random(1)<0.6)_l.flash=0.4;
        array_push(_l.cola,{t:irandom_range(45,110),s:choose("trueno_lejos","trueno_largo"),v:0.6*_k});
    }
}
/// Intensidad del destello en esta sala: entra por los ventanales; fuera, de lleno.
function tlc_lluvia_destello() {
    if(!variable_global_exists("lluvia") || global.lluvia.flash<=0)return 0;
    if(global.lluvia.al_aire)return global.lluvia.flash*0.6;
    return tlc_lluvia_filtro()>0.5?global.lluvia.flash*0.22:0;
}

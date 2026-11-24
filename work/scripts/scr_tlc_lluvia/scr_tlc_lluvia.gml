/// v1.1: la tormenta. Lluvia todo el tiempo, truenos de vez en cuando y relampagos.
/// - La lluvia es una grabacion real (snd_tlc_lluvia, 15 min, aportada por el usuario). Suena en un emisor con un
///   filtro paso bajo (audio_effect LPF2): dentro del edificio el filtro la apaga como tras los ventanales; al aire
///   libre (zonas con suelo "exterior", como la terraza) se abre y suena tal cual. El corte se desliza al cruzar.
/// - Las salas seguras (sin ventanas) la oyen menos y bajo tierra (sotano) casi nada, sin relampagos.
/// La llama tlc_audio_step (scr_tlc_audio); el destello lo dibuja obj_tlc_luz con tlc_lluvia_destello.

function tlc_lluvia_init() {
    if(variable_global_exists("lluvia"))return;
    global.lluvia={voz:-1,nivel:0,corte:20000,espera:60*irandom_range(10,20),flash:0,flash2:0,cola:[],al_aire:false,
        bus:undefined,filtro:undefined,emisor:-1};
}
/// Emisor con su bus y el filtro paso bajo (una sola vez).
function tlc_lluvia_audio_init() {
    var _l=global.lluvia;
    if(_l.emisor!=-1)return;
    _l.bus=audio_bus_create();
    _l.filtro=audio_effect_create(AudioEffectType.LPF2,{cutoff:20000,q:0.7});
    _l.bus.effects[0]=_l.filtro;
    _l.emisor=audio_emitter_create();
    audio_emitter_bus(_l.emisor,_l.bus);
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
/// Mantiene la grabacion sonando en el emisor filtrado al volumen pedido; la para cuando ya no se oye.
/// Empieza en un punto al azar de los 15 minutos: cada partida suena distinta.
function tlc_lluvia_voz(_voz,_nivel) {
    if(_nivel<0.002) {
        if(_voz!=-1)audio_stop_sound(_voz);
        return -1;
    }
    if(_voz==-1 || !audio_is_playing(_voz)) {
        tlc_lluvia_audio_init();
        var _v=audio_play_sound_on(global.lluvia.emisor,snd_tlc_lluvia,true,0,_nivel);
        audio_sound_set_track_position(_v,random(840));
        return _v;
    }
    audio_sound_gain(_voz,_nivel,0);
    return _voz;
}
function tlc_lluvia_step() {
    tlc_lluvia_init();
    var _l=global.lluvia,_g=tlc_audio_ganancia(true);
    var _juego=global.menu=="juego" && !global.muerto && room!=rm_prologo && room!=rm_final;
    var _titulo=room==rm_inicio;
    var _a=instance_find(obj_alan,0);
    var _nv=0,_corte=20000,_filtro=tlc_lluvia_filtro();
    _l.al_aire=false;
    if(_titulo)_nv=0.3;   // la torre bajo la lluvia, en la pantalla de titulo (sin filtro: fuera)
    else if(_juego) {
        _l.al_aire=tlc_lluvia_al_aire(_a);
        if(_l.al_aire)_nv=0.85;
        else {_nv=0.75*_filtro;_corte=_filtro>0.5?(_filtro<1?420:650):300;}   // tras los cristales; menos sin ventanas
    }
    // Cambio gradual al cruzar la puerta de la terraza: volumen y corte del filtro se deslizan.
    _l.nivel=lerp(_l.nivel,_nv*_g,0.04);
    _l.corte=exp(lerp(ln(_l.corte),ln(_corte),0.05));
    _l.voz=tlc_lluvia_voz(_l.voz,_l.nivel);
    if(!is_undefined(_l.filtro))_l.filtro.cutoff=_l.corte;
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

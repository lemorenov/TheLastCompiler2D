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
        else {
            _nv=0.75*_filtro;_corte=_filtro>0.5?(_filtro<1?420:650):300;   // tras los cristales; menos sin ventanas
            // v1.1 (lobby): junto a la fachada de vidrio la lluvia se oye mas fuerte y menos apagada.
            var _f=tlc_lluvia_fachada(_a);
            if(_f>0){_nv+=0.2*_f;_corte=lerp(_corte,3200,_f);}
        }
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

// ---------------------------------------------------------------------------------------------------------------
// v1.1 (Piso 2): EL ZUMBIDO DE LOS SERVIDORES. Las salas con suelo "rejilla" (la sala de servidores) zumban: el sonido
// sube al acercarse y, cerca de ellas, tus pasos apenas se oyen y los infectados de dentro oyen peor (scr_tlc_mundo).

/// 1 dentro de una sala de servidores; baja hasta 0 a _margen px de ella (0 = solo dentro).
function tlc_zumbido_factor(_x,_y,_margen) {
    if(!tlc_mapa_activo())return 0;
    var _d=global.mapa_actual,_mejor=0;
    for(var _i=0;_i<array_length(_d.zonas);_i++) {
        var _z=_d.zonas[_i];
        if(_z[6]!="rejilla")continue;
        var _dx=max(_z[0]-_x,0,_x-(_z[0]+_z[2])),_dy=max(_z[1]-_y,0,_y-(_z[1]+_z[3]));
        var _dist=sqrt(_dx*_dx+_dy*_dy);
        if(_dist<=0)return 1;
        if(_margen>0)_mejor=max(_mejor,1-_dist/_margen);
    }
    return _mejor;
}
function tlc_zumbido_step() {
    if(!variable_global_exists("zumbido"))global.zumbido={voz:-1,nivel:0};
    var _z=global.zumbido,_obj=0;
    var _a=instance_find(obj_alan,0);
    if(global.menu=="juego" && !global.muerto && instance_exists(_a))_obj=0.55*tlc_zumbido_factor(_a.x,_a.y,256);
    _z.nivel=lerp(_z.nivel,_obj*tlc_audio_ganancia(true),0.05);
    if(_z.nivel<0.002){if(_z.voz!=-1)audio_stop_sound(_z.voz);_z.voz=-1;return;}
    if(_z.voz==-1 || !audio_is_playing(_z.voz))_z.voz=audio_play_sound(snd_tlc_zumbido_servidores,0,true,_z.nivel);
    else audio_sound_gain(_z.voz,_z.nivel,0);
}
/// v1.1 (Piso 1): luces con sensor de presencia. Se encienden cuando Alan se mueve cerca (caminando o corriendo; el
/// sigilo, por debajo de 1,2 px por fotograma, no las dispara) y se apagan poco a poco unos segundos despues.
function tlc_sensor_step() {
    if(!tlc_mapa_activo() || !variable_struct_exists(global.mapa_actual,"luces"))return;
    var _d=global.mapa_actual,_r=room_get_name(room),_n=array_length(_d.luces);
    if(!variable_global_exists("sensores") || global.sensores.sala!=_r || array_length(global.sensores.n)!=_n)
        global.sensores={sala:_r,n:array_create(_n,0),t:array_create(_n,0),ax:-1,ay:-1};
    var _s=global.sensores,_a=instance_find(obj_alan,0),_v=0;
    if(instance_exists(_a)) {
        if(_s.ax>=0)_v=point_distance(_a.x,_a.y,_s.ax,_s.ay);
        _s.ax=_a.x;_s.ay=_a.y;
    }
    for(var _i=0;_i<_n;_i++) {
        var _l=_d.luces[_i];
        if(_l[3]!="sensor")continue;
        if(instance_exists(_a) && _v>1.2 && !global.pausa && point_distance(_a.x,_a.y,_l[0],_l[1])<_l[2]*1.3) {
            if(_s.t[_i]<=0 && _s.n[_i]<0.05)tlc_sonido_vol("sensor_clic",0.45);   // v1.1: el rele y el fluorescente al encenderse
            _s.t[_i]=150;
        }
        if(_s.t[_i]>0){_s.t[_i]--;_s.n[_i]=min(1,_s.n[_i]+0.15);}
        else _s.n[_i]=max(0,_s.n[_i]-0.02);
    }
}
/// Intensidad (0-1) de la luz de sensor _i (0 si no hay estado).
function tlc_sensor_nivel(_i) {
    if(!variable_global_exists("sensores") || _i>=array_length(global.sensores.n))return 0;
    return global.sensores.n[_i];
}
/// Cuanto ilumina a (x, y) una luz de sensor encendida (0-1): los infectados lo ven desde mas lejos.
function tlc_sensor_factor(_x,_y) {
    if(!tlc_mapa_activo() || !variable_struct_exists(global.mapa_actual,"luces") || !variable_global_exists("sensores"))return 0;
    var _d=global.mapa_actual,_f=0;
    for(var _i=0;_i<array_length(_d.luces) && _i<array_length(global.sensores.n);_i++) {
        var _l=_d.luces[_i];
        if(_l[3]=="sensor" && point_distance(_x,_y,_l[0],_l[1])<_l[2])_f=max(_f,global.sensores.n[_i]);
    }
    return _f;
}
/// v1.1 (lobby): cercania (0-1) de Alan a una fachada de vidrio (mueble "fachada"): 1 pegado al cristal, 0 a 12 baldosas.
function tlc_lluvia_fachada(_a) {
    if(!tlc_mapa_activo() || !instance_exists(_a) || !variable_struct_exists(global.mapa_actual,"muebles"))return 0;
    var _ms=global.mapa_actual.muebles,_f=0;
    for(var _i=0;_i<array_length(_ms);_i++) {
        var _m=_ms[_i];if(_m[4]!="fachada")continue;
        var _dx=max(_m[0]-_a.x,0,_a.x-(_m[0]+_m[2])),_dy=max(_m[1]-_a.y,0,_a.y-(_m[1]+_m[3]));
        _f=max(_f,clamp(1-(sqrt(_dx*_dx+_dy*_dy)-16)/176,0,1));
    }
    return _f;
}
/// v1.1 (parqueadero): goteo. Cada pocos segundos cae una gota en algun charco, a un volumen distinto.
function tlc_goteo_step() {
    if(!variable_global_exists("goteo"))global.goteo={espera:120};
    if(room!=rm_sotano || global.menu!="juego" || global.pausa || global.muerto)return;
    global.goteo.espera--;
    if(global.goteo.espera>0)return;
    global.goteo.espera=irandom_range(90,360);
    tlc_sonido_vol("gota",0.12+random(0.25));
}

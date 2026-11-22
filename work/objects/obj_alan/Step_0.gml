// v1.1: agarrado por un infectado: ni se mueve ni dispara; forcejea con E, Espacio o clic (tlc_agarre_paso).
if(tlc_agarre_activo()) {
    if(tlc_simulacion())tlc_agarre_paso(keyboard_check_pressed(ord("E")) || keyboard_check_pressed(vk_space) || mouse_check_button_pressed(mb_left));
    image_speed=0;
    exit;
}
if(tlc_simulacion())tlc_combate(id);
// Bloqueo unico calculado antes de todos los Step.
if (global.input_locked) {
    switch (facing) {
        case "up": sprite_index = spr_alan_idle_up; break;
        case "down": sprite_index = spr_alan_idle_down; break;
        case "left": sprite_index = spr_alan_idle_left; break;
        case "right": sprite_index = spr_alan_idle_right; break;
    }
    image_index = 0;
    image_speed = 0;
    exit;
}
// 1. DETECTAR TECLAS
var h = keyboard_check(ord("D"))
      - keyboard_check(ord("A"));

var v = keyboard_check(ord("S"))
      - keyboard_check(ord("W"));

// 2. GUARDAR DIRECCIÓN
if (h > 0) {
    facing = "right";
}
else if (h < 0) {
    facing = "left";
}
else if (v > 0) {
    facing = "down";
}
else if (v < 0) {
    facing = "up";
}

// 3. NORMALIZAR MOVIMIENTO DIAGONAL
var longitud = point_distance(0, 0, h, v);

if (longitud > 0) {
    h /= longitud;
    v /= longitud;
}

// 4. CALCULAR MOVIMIENTO
// v1.1: Shift, sigilo; Espacio, correr (scr_tlc_mundo, tlc_alan_velocidad).
var _sigilo=keyboard_check(vk_shift);
var _correr=!_sigilo && keyboard_check(vk_space);
var _velocidad=tlc_alan_velocidad(_sigilo,_correr);
var dx = h * _velocidad;
var dy = v * _velocidad;

var old_x = x;
var old_y = y;


// ========================================
// COLISIONES CON PAREDES Y PUERTAS
// ========================================

// Movimiento horizontal
var puerta_h = instance_place(
    x + dx, y, obj_puerta_alan
);

var libre_h = (
    puerta_h == noone || puerta_h.abierta
);

if (!place_meeting(x + dx, y, obj_pared) && libre_h) {
    x += dx;
}

// Movimiento vertical
var puerta_v = instance_place(
    x, y + dy, obj_puerta_alan
);

var libre_v = (
    puerta_v == noone || puerta_v.abierta
);

if (!place_meeting(x, y + dy, obj_pared) && libre_v) {
    y += dy;
}


// Límites de la habitación
x = clamp(x, 8, room_width - 8);
y = clamp(y, 21, room_height - 1);

// 5. COMPROBAR MOVIMIENTO REAL
var moving = (x != old_x || y != old_y);
tlc_pasos(id,moving,_sigilo,_correr);
// Face the actual slide along obstacles, not the blocked input axis.
if(moving) {
    if(abs(x-old_x)>abs(y-old_y)+0.001)facing=x>old_x?"right":"left";
    else if(abs(y-old_y)>abs(x-old_x)+0.001)facing=y>old_y?"down":"up";
}

// 6. SELECCIONAR ANIMACIÓN
var new_sprite = spr_alan_idle_down;

if (moving) {

    switch (facing) {
        case "down":
            new_sprite = spr_alan_walk_down;
            break;

        case "up":
            new_sprite = spr_alan_walk_up;
            break;

        case "left":
            new_sprite = spr_alan_walk_left;
            break;

        case "right":
            new_sprite = spr_alan_walk_right;
            break;
    }

}
else {

    switch (facing) {
        case "down":
            new_sprite = spr_alan_idle_down;
            break;

        case "up":
            new_sprite = spr_alan_idle_up;
            break;

        case "left":
            new_sprite = spr_alan_idle_left;
            break;

        case "right":
            new_sprite = spr_alan_idle_right;
            break;
    }
}

// 7. ACTUALIZAR SPRITE
if (sprite_index != new_sprite) {
    sprite_index = new_sprite;
}

// 8. VELOCIDAD DE ANIMACIÓN
image_speed = moving ? (_sigilo?0.5:(_correr?1.4:1)) : 0;




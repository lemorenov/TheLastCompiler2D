tlc_init();

// ========================================
// THE LAST COMPILER 2D
// OBJ_ALAN - CREATE
// ========================================

// Velocidad de movimiento
move_speed = 2.5;

// Dirección inicial del personaje
facing = "down";

// Máscara de colisión independiente
mask_index = spr_alan_hitbox;

// Animación inicial
sprite_index = spr_alan_idle_down;
image_index = 0;
image_speed = 0;

// El gestor es dueno del estado modal.


// ========================================
// SISTEMA DE OBJETOS OBTENIDOS
// ========================================

// Inicializar el estado del popup
// solamente si aun no existe.

if (!variable_global_exists("popup_objeto_activo")) {
    global.popup_objeto_activo = false;
}

paso_reloj=0;

walk_phase=1;walk_frame=1;walk_moving=false;

aim_angle=270;aim_facing="down";aim_dir8=6;

aim_flip=1;

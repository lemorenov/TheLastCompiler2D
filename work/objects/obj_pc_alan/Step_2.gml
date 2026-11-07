
// ========================================
// THE LAST COMPILER 2D
// OBJ_PC_ALAN - END STEP
// ========================================

// Buscar el escritorio de Alan
if (instance_exists(obj_escritorio_alan)) {

    var escritorio = instance_nearest(
        x, y, obj_escritorio_alan
    );

    // Dibujar el computador delante del escritorio
    depth = escritorio.depth - 1;
}


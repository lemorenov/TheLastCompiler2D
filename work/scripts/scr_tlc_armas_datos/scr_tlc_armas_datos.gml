// GENERADO por tools/generar_armas.py. No editar a mano.
/// Punto del arma de Alan v2 relativo a sus pies, mirando a la derecha (el juego refleja la x a la izquierda).
/// _tipo: "boca" (canon / punta) o "casquillo". _base: 0 der, 1 diag. arriba, 2 arriba, 3 abajo, 4 diag. abajo.
function tlc_arma_v2_punto(_arma,_base,_tipo) {
    switch(_arma+"_"+string(_base)+"_"+_tipo) {
        case "cuchillo_0_boca": return [12.0,-9.5];
        case "cuchillo_1_boca": return [9.4,-18.6];
        case "cuchillo_2_boca": return [2.5,-25.0];
        case "cuchillo_3_boca": return [3.5,1.0];
        case "cuchillo_4_boca": return [10.1,-1.6];
        case "pistola_0_boca": return [14.0,-14.0];
        case "pistola_0_casquillo": return [9.0,-15.0];
        case "pistola_1_boca": return [9.6,-23.2];
        case "pistola_1_casquillo": return [5.4,-20.3];
        case "pistola_2_boca": return [0.0,-35.0];
        case "pistola_2_casquillo": return [-1.0,-30.0];
        case "pistola_3_boca": return [8.0,2.0];
        case "pistola_3_casquillo": return [9.0,-3.0];
        case "pistola_4_boca": return [13.4,-3.4];
        case "pistola_4_casquillo": return [10.6,-7.6];
        case "magnum_0_boca": return [16.0,-14.5];
        case "magnum_1_boca": return [9.6,-24.6];
        case "magnum_2_boca": return [-2.5,-35.0];
        case "magnum_3_boca": return [8.5,2.0];
        case "magnum_4_boca": return [14.1,-2.4];
        case "escopeta_0_boca": return [16.0,-10.0];
        case "escopeta_0_casquillo": return [2.0,-11.0];
        case "escopeta_1_boca": return [10.1,-22.2];
        case "escopeta_1_casquillo": return [-0.5,-13.0];
        case "escopeta_2_boca": return [-1.0,-37.0];
        case "escopeta_2_casquillo": return [-2.0,-23.0];
        case "escopeta_3_boca": return [8.0,5.0];
        case "escopeta_3_casquillo": return [9.0,-9.0];
        case "escopeta_4_boca": return [14.2,0.1];
        case "escopeta_4_casquillo": return [5.0,-10.5];
        case "mp5_0_boca": return [13.0,-10.0];
        case "mp5_0_casquillo": return [5.0,-11.0];
        case "mp5_1_boca": return [8.4,-20.3];
        case "mp5_1_casquillo": return [2.1,-15.3];
        case "mp5_2_boca": return [-2.0,-35.0];
        case "mp5_2_casquillo": return [-3.0,-27.0];
        case "mp5_3_boca": return [8.0,3.0];
        case "mp5_3_casquillo": return [9.0,-5.0];
        case "mp5_4_boca": return [12.3,-1.6];
        case "mp5_4_casquillo": return [7.3,-7.9];
        case "ak_0_boca": return [16.0,-10.5];
        case "ak_0_casquillo": return [3.0,-11.0];
        case "ak_1_boca": return [9.7,-22.5];
        case "ak_1_casquillo": return [0.2,-13.7];
        case "ak_2_boca": return [-2.5,-37.0];
        case "ak_2_casquillo": return [-3.0,-24.0];
        case "ak_3_boca": return [8.5,5.0];
        case "ak_3_casquillo": return [9.0,-8.0];
        case "ak_4_boca": return [14.3,-0.3];
        case "ak_4_casquillo": return [5.4,-9.8];
    }
    return [8,-12];
}
/// Angulo de cada base (grados, antihorario), para el fogonazo.
function tlc_arma_v2_angulo(_base) {
    switch(_base){case 1:return 45;case 2:return 90;case 3:return 270;case 4:return 315;}
    return 0;
}

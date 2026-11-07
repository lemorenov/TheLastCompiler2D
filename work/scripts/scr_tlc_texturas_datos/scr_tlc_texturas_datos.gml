// GENERADO por tools/generar_texturas.py. No editar a mano.
/// Primer fotograma de spr_tlc_suelo para un tipo de suelo (2 variantes seguidas), o -1.
function tlc_suelo_frame(_tipo) {
    switch(_tipo) {
        case "pasillo": return 0;
        case "moqueta_azul": return 2;
        case "moqueta_gris": return 4;
        case "moqueta_roja": return 6;
        case "madera": return 8;
        case "baldosa": return 10;
        case "vinilo": return 12;
        case "tecnico": return 14;
        case "rejilla": return 16;
        case "hormigon": return 18;
        case "seguridad": return 20;
        case "exterior": return 22;
        case "marmol": return 24;
        case "clinico": return 26;
        case "asfalto": return 28;
    }
    return -1;
}

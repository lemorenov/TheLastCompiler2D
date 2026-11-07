// GENERADO por tools/generar_muebles.py. No editar a mano.
/// Primer fotograma de spr_tlc_mueble para el tipo (16 modulos por tipo) o -1 si no es modular.
function tlc_mueble_base(_tipo) {
    switch(_tipo) {
        case "mesa": return 0;
        case "mostrador": return 16;
        case "archivo": return 32;
        case "servidor": return 48;
        case "banco": return 64;
        case "consola": return 80;
        case "comedor": return 96;
        case "cocina": return 112;
        case "taquillas": return 128;
        case "banco_vest": return 144;
        case "estante": return 160;
        case "cajas": return 176;
        case "taller": return 192;
        case "cctv": return 208;
        case "camilla": return 224;
        case "capsula": return 240;
        case "reunion": return 256;
        case "sofa": return 272;
        case "planta": return 288;
        case "agua": return 304;
    }
    return -1;
}
/// Fotogramas de spr_tlc_accesorio que pueden ir encima de un tipo de mueble.
function tlc_mueble_accesorios(_tipo) {
    switch(_tipo) {
        case "mesa": return [0,2,3,5,6,7,8,9,1,4];
        case "mostrador": return [3,6,0,9,5,14];
        case "reunion": return [3,5,8,9,15,4];
        case "comedor": return [5,15,3];
        case "banco": return [11,12,3,0,12,14];
        case "taller": return [13,15,3];
    }
    return [];
}

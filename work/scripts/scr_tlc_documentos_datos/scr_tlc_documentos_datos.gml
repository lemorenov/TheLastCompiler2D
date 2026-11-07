// GENERADO por tools/generar_documentos.py. No editar a mano.
/// 0.83: soporte de un documento: [fotograma, x, y, ancho, alto, r, g, b, separacion, escala, manuscrito, pantalla].
/// fotograma -1: sin soporte (lo que Alan observa). Coordenadas dentro del sprite spr_tlc_documento (320 x 272).
function tlc_doc_soporte(_s) {
    switch(_s) {
        case "papel": return [0,62,24,196,228,40,36,34,15,0.8,0,0];
        case "cuaderno": return [1,78,25,186,232,34,46,112,16,0.8,1,0];
        case "postit": return [2,86,70,148,142,44,40,60,16,0.8,1,0];
        case "ficha": return [3,56,112,208,136,40,38,36,15,0.78,0,0];
        case "pantalla": return [4,50,34,220,168,128,232,148,14,0.78,0,1];
        case "placa": return [5,54,64,212,148,36,38,42,16,0.82,0,0];
        case "grabadora": return [6,70,76,180,182,52,52,64,15,0.78,0,0];
        case "movil": return [7,98,40,124,192,226,232,236,14,0.7,0,1];
        case "pizarra": return [8,32,36,256,180,226,230,218,17,0.85,1,0];
        case "diario": return [9,64,24,192,232,52,36,30,16,0.8,1,0];
        case "expediente": return [10,60,66,200,188,32,32,38,15,0.78,0,0];
        case "examen": return [-1,70,96,180,120,226,214,170,17,0.85,0,0];
    }
    return tlc_doc_soporte("papel");
}
/// Fotogramas de las manchas de sangre que se superponen: 12 y 13.
function tlc_doc_sangre_frame(_n) { return 12 + clamp(_n - 1, 0, 1); }
/// Soporte, autor, fecha y sangre (0, 1 o 2) de cada nota, por su clave.
function tlc_doc_meta(_clave) {
    switch(_clave) {
        case "leo_credencial": return ["ficha","","",1];
        case "p4_cinta_0001": return ["papel","Etiqueta de la cinta","",0];
        case "p3_caja_b": return ["expediente","Tesoreria / contabilidad B","",0];
        case "p2_paciente_cero": return ["expediente","Radiologia, enfermeria P2","Hace tres dias",1];
        case "dir_contrato": return ["expediente","German Augusto Osorio","",0];
        case "sot_tec": return ["pantalla","","",0];
        case "sot_rampa": return ["examen","","",0];
        case "sot_garaje": return ["postit","","",0];
        case "p2_usabilidad": return ["expediente","Laboratorio de usabilidad","",0];
        case "p2_observacion": return ["grabadora","","Hoy, 15:01",1];
        case "p2_biobanco": return ["pantalla","","",2];
        case "p1_puertas": return ["examen","","",0];
        case "p1_exposicion": return ["placa","","",0];
        case "p1_cctv": return ["pantalla","","",0];
        case "p1_guarderia": return ["papel","","",0];
        case "p1_vigilante": return ["diario","R. Castano, vigilante nocturno","",1];
        case "p4_noc": return ["pantalla","","",0];
        case "p4_lucernario": return ["examen","","",0];
        case "p4_helpdesk": return ["pantalla","","",0];
        case "p4_sysadmin": return ["pantalla","","",0];
        case "p4_cintas": return ["papel","Equipo de sistemas","",0];
        case "p4_montacargas": return ["placa","","",0];
        case "p3_rrhh": return ["ficha","Recursos humanos","",0];
        case "p3_balcon": return ["examen","","",0];
        case "p3_entrevista": return ["grabadora","","",0];
        case "p3_microfilm": return ["pantalla","","",0];
        case "p5_leo": return ["cuaderno","Leo","",0];
        case "p5_pizarra": return ["pizarra","","",0];
        case "p5_recreativa": return ["postit","L.","",0];
        case "p5_agenda": return ["cuaderno","Secretaria de direccion","Hoy",0];
        case "p5_director": return ["diario","G. A. O.","Dia 3 del despliegue",0];
        case "p5_planos": return ["papel","","",0];
        case "p5_ux": return ["postit","","",0];
        case "p5_jefe": return ["postit","Jefe de desarrollo","",0];
        case "p5_video": return ["pantalla","","Hoy, 15:00",0];
        case "p5_kanban": return ["pizarra","","",0];
        case "p5_aula": return ["pizarra","","",0];
        case "pas_nota": return ["cuaderno","Leo","",0];
        case "esc_nota": return ["placa","","",0];
        case "p4_informe": return ["expediente","Seguridad de LabGit","",0];
        case "p3_guia": return ["papel","Administracion de bases de datos","",0];
        case "p3_informe": return ["papel","Seguridad P3","Hoy",1];
        case "p2_nota": return ["papel","Laboratorio de I+D","",0];
        case "p1_sofia": return ["movil","","Hoy, 15:42",0];
        case "p1_informe": return ["movil","","Borrador sin enviar",0];
        case "dir_nota": return ["expediente","Secretaria de direccion","",0];
        case "diario_tecnico_1": return ["diario","Tomas R., tecnico de I+D","2 de noviembre",0];
        case "diario_tecnico_2": return ["diario","Tomas R.","3 de noviembre",0];
        case "diario_tecnico_3": return ["diario","Tomas R.","4 de noviembre",1];
        case "diario_tecnico_4": return ["diario","","5 de noviembre, 11:40",2];
    }
    if(string_pos("prof_",_clave)==1)return ["cuaderno","","",0];
    if(string_pos("f2_secreto_",_clave)==1)return ["expediente","","",0];
    if(string_pos("repaso:",_clave)==1)return ["cuaderno","Apuntes de Alan","",0];
    return ["papel","","",0];
}

if (instance_number(obj_gestor_partida) > 1) { instance_destroy(); exit; }
persistent = true;
tlc_init();
logo_frames = 0;
logos_vistos = false;
menu_indice = 0;
menu_aviso = "";
if (!instance_exists(obj_popup_objeto)) instance_create_depth(0, 0, -15000, obj_popup_objeto);
display_set_gui_size(640, 352);
gpu_set_texfilter(false);

depth=-14000;
if(!instance_exists(obj_tlc_luz))instance_create_depth(0,0,10000,obj_tlc_luz);

tlc_audio_init();

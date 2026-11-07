depth=-y;
var _stride=object_index==obj_leo_jefe?64:(object_index==obj_director?48:32);
tlc_walk_step(id,_stride,tlc_simulacion() && vida>0 && image_speed>0);
// A supernatural dash holds a forward pose instead of cycling legs at sprint speed.
if(object_index==obj_director && fase_director=="rafaga" && walk_moving){walk_frame=0;image_index=0;}

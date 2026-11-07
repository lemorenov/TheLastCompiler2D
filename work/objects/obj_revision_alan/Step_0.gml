if(keyboard_check_pressed(vk_space))paused=!paused;
if(keyboard_check_pressed(vk_tab)){automatic=!automatic;clock=0;}
if(keyboard_check_pressed(ord("R"))){px=160;py=180;phase=0;moving=false;automatic=false;paused=false;facing="down";}
if(paused) {
 if(keyboard_check_pressed(ord("N"))){phase=(phase+0.25) mod 4;moving=true;}
 if(keyboard_check_pressed(vk_left))facing="left";
 if(keyboard_check_pressed(vk_right))facing="right";
 if(keyboard_check_pressed(vk_up))facing="up";
 if(keyboard_check_pressed(vk_down))facing="down";
 exit;
}
var _h=keyboard_check(ord("D"))-keyboard_check(ord("A"));
var _v=keyboard_check(ord("S"))-keyboard_check(ord("W"));
if(automatic) {
 clock=(clock+1) mod 320;
 var _dirs=["down","left","right","up"];facing=_dirs[floor(clock/80)];
 moving=(clock mod 80)<56;
 if(moving)phase=tlc_walk_advance(phase,keyboard_check(vk_shift)?0.75:1.5,48);
 exit;
}
if(_h!=0)facing=_h>0?"right":"left";else if(_v!=0)facing=_v>0?"down":"up";
var _len=point_distance(0,0,_h,_v),_speed=keyboard_check(vk_shift)?0.75:1.5;
var _ox=px,_oy=py;
if(_len>0){px=clamp(px+_h/_len*_speed,24,296);py=clamp(py+_v/_len*_speed,104,276);}
var _dist=point_distance(_ox,_oy,px,py);moving=_dist>0.001;
if(moving)phase=tlc_walk_advance(phase,_dist,48);

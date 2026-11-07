// Clean Up may run immediately when a duplicate destroys itself during Create.
sombra=-1;
if(instance_number(obj_tlc_luz)>1){instance_destroy();exit;}
persistent=true;

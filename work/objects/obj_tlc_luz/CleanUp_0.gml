// Safe for partial creation, lost surfaces and repeated cleanup.
if(variable_instance_exists(id,"sombra")) {
    if(surface_exists(sombra))surface_free(sombra);
    sombra=-1;
}

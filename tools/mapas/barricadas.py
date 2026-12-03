"""v1.1: barricadas de la torre (montones de mesas, sillas, tablones y cinta): estrechan el paso y obligan a dar rodeos.

{room: [(x, y, ancho, alto, motivo)]} en baldosas. Son muebles sólidos ('barricada'): no se atraviesan ni se apartan.
Dos clases: las que CORTAN un pasillo (hay que dar la vuelta por otro) y las que lo ESTRECHAN (queda un hueco de una
baldosa: un cuello de botella). Ninguna puede cortar el camino a lo obligatorio (tools/test_mapa_v2.py comprueba el
recorrido con ellas). Vista: python tools/vista_plano_piso.py rm_piso3 (y el resto de rooms).
"""
BARRICADAS = {
    'rm_piso3': [
        (46, 23, 2, 3, 'corta el pasillo central al este: al cuarto de seguridad se llega por el pasillo sur'),
        (18, 36, 2, 2, 'corta el pasillo sur al oeste: a los banos H, por el pasillo oeste'),
        (31, 15, 3, 1, 'estrecha el pasillo norte del nucleo'),
        (3, 10, 3, 1, 'estrecha el pasillo oeste, frente a la oficina de Alan'),
    ],
    'rm_piso2': [
        (20, 23, 2, 3, 'corta el pasillo central: del ala oeste al este se va por el pasillo sur'),
        (33, 15, 2, 2, 'corta el pasillo norte del nucleo en dos'),
        (30, 36, 2, 1, 'estrecha el pasillo sur'),
    ],
    'rm_piso1': [
        (33, 23, 2, 3, 'corta el pasillo central: se rodea el nucleo por el norte'),
        (44, 36, 2, 2, 'corta el pasillo sur al este: al cuarto de seguridad, por la cafeteria'),
        (3, 32, 4, 1, 'estrecha el pasillo oeste (sur)'),
        (25, 16, 3, 1, 'estrecha el pasillo norte del nucleo'),
    ],
    'rm_lobby': [
        (11, 23, 2, 3, 'corta el pasillo central al oeste: desde la escalera se baja por recepcion o el pasillo sur'),
        (24, 27, 7, 1, 'barricada de la manana ante el atrio (oeste)'),
        (34, 27, 7, 1, 'barricada de la manana ante el atrio (este): solo queda el hueco frente a los ascensores'),
        (54, 36, 2, 2, 'corta el pasillo sur al este'),
    ],
    'rm_sotano': [
        (5, 21, 12, 1, 'barrera de hormigon al oeste del nucleo: solo se pasa por el hueco junto a la isla'),
        (47, 23, 12, 1, 'barrera de hormigon al este del nucleo: solo se pasa junto a la jardinera'),
    ],
}

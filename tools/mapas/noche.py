"""0.84: la noche avanza. Infectados que aparecen en los pisos que Alan ya dejó atrás.

Cada entrada es (clave, x, y, patrulla_x, patrulla_y, etapa): el infectado solo aparece cuando tlc_etapa() alcanza
esa etapa (2: Alan ya tiene la tarjeta de P4 y baja a P3; 3: fusible; 4: pase de recepción; 5: Primer Compilador o
llave del parqueadero). Volver atrás deja de ser seguro. Una vez muertos, siguen muertos (global.enemigos).

Van por los pasillos (sin islas de muebles) y lejos de las llegadas de la escalera de servicio y los ascensores.
"""


def P(x, y):
    return x * 16 + 8, y * 16 + 8


NOCHE = {
    'rm_p5': [('tarde_p5_01', *P(44, 24), *P(20, 24), 2), ('tarde_p5_02', *P(20, 36), *P(38, 36), 2)],   # v1.1: plano fiel
    'rm_p4': [('tarde_p4_01', *P(40, 24), *P(20, 24), 3), ('tarde_p4_02', *P(20, 36), *P(40, 36), 3)],   # v1.1: Piso 2
    'rm_p3': [('tarde_p3_01', *P(20, 24), *P(44, 24), 4), ('tarde_p3_02', *P(12, 36), *P(44, 36), 4)],   # v1.1: Piso 1
    'rm_p2': [('tarde_p2_01', *P(20, 16), *P(50, 17), 5), ('tarde_p2_02', *P(72, 16), *P(96, 17), 5)],
    'rm_p1': [('tarde_p1_01', *P(10, 24), *P(44, 24), 5)],   # v1.1: lobby
}

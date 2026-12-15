# Prueba completa de la v1.1 en GameMaker (torre de 3 pisos)

Estado: los planos de los cinco niveles están en el juego y la torre está consolidada (rooms con su nombre real, piso
antiguo `rm_p2` quitado). Las 43 suites de `tools/run_validation.py` pasan, pero **no sustituyen jugar en GameMaker**.

Rooms: `rm_piso3` (Piso 3, oficina de Alan), `rm_piso2` (Piso 2), `rm_piso1` (Piso 1), `rm_lobby` (planta baja),
`rm_sotano` (parqueadero), sus salas seguras `rm_piso3_segura`, `rm_piso2_segura`, `rm_piso1_segura` y
`rm_sotano_segura`, y el despacho opcional `rm_direccion`.

Antes de empezar: al abrir el proyecto, si GameMaker pregunta por cambios en disco, **Recargar** (nunca Guardar).

## Recorrido

| # | Dónde | Qué hacer | Qué debe pasar |
|---|-------|-----------|----------------|
| 1 | Título | Nueva partida | Prólogo completo y llegada a la oficina de Alan (Piso 3) |
| 2 | Piso 3 | Abrir los cajones de la oficina, guardar en el cuarto de seguridad | Linterna, cuchillo y llave del archivo; guardado manual |
| 3 | Piso 3 | Escaleras de emergencia (ala oeste) | Se baja al Piso 2; objetivo: tarjeta de mantenimiento |
| 4 | Piso 2 | Taller → almacén → archivo (fusible) → cuadro eléctrico | El cuadro da energía; la reja de la jaula de racks se abre |
| 5 | Piso 2 | Jaula: módulo DATOS y tarjeta; bajar por las escaleras | Se baja al Piso 1 con la tarjeta |
| 6 | Piso 1 | Caminar cerca de una luz; repetir con Shift | Con paso normal se enciende; con sigilo, no |
| 7 | Piso 1 | Ticket → sala de QA (llave) → cubículo 5 (pase) → open space (LÓGICA) | Objetivo «Activa el Primer Compilador» |
| 8 | Lobby | Bajar con el pase; Vigilancia con la llave del Piso 3 | Las cámaras dicen qué módulo falta |
| 9 | Lobby | Encajar los tres módulos en el monumento | El acceso de mantenimiento de su base se abre |
| 10 | Lobby | Auditorio con la llave ; | Llave { } (despacho del director, opcional, Piso 3) |
| 11 | Sótano | Bajar por la escalerilla; guardar en la garita | Plazas numeradas, oscuridad total, sala segura |
| 12 | Sótano | Ir al carril norte | Cinemática de Leo y combate; al caer suelta las llaves |
| 13 | Sótano | Plaza 17: subir al carro | Final y vuelta al título |

## Además

- **Guardar y cargar** tras cerrar y abrir el ejecutable, en cada sala segura.
- **Morir y reintentar** en el lobby (infectados lentos pero muchos) y con Leo (la segunda vez, cinemática corta).
- **Reaparecer (HU-19)**: morir en cada uno de los cinco niveles y pulsar **C**. Alan debe aparecer en la última sala
  segura visitada (o en su oficina, si muere en el Piso 3 antes de la primera) con 50 de salud, y conservar las llaves,
  las puertas abiertas y los objetivos del diario. Comprobar también que **cargar una ranura** sigue funcionando.
- **Partida antigua**: la ranura 1 se guardó con los nombres de rooms anteriores; debe cargar en la sala segura del
  Piso 1 (la migración la hace `tlc_save_migrar`).
- **Opcionales**: despacho del director (llave { }), las 4 salas secretas, los 6 expedientes, las 20 figuras Momo
  (premio: armadura) y las 14 notas de profesores.
- **Ambiente**: lluvia apagada dentro y normal en la terraza del Piso 3; relámpagos en la fachada del lobby; zumbido
  de los servidores en el Piso 2.

Si algo falla, anotar sala, pasos, lo esperado, lo observado y el mensaje de error (o una captura).

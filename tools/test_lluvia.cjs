// v1.1: tormenta (scr_tlc_lluvia) y vista de habitación (scr_tlc_visual). Ejecuta el GML real con simulaciones;
// no es GameMaker: no se escucha el sonido ni se ve la imagen.
const fs = require('fs'), vm = require('vm'), assert = require('assert');
let voces = new Map(), siguiente = 1, sonados = [], azar = 0.5;
const zonas = [
  [0, 0, 400, 100, 'PN', 'Pasillo norte', 'pasillo', ''],
  [0, 120, 200, 120, '501', 'Oficina', 'moqueta_azul', ''],
  [220, 120, 600, 300, '507', 'Open plan', 'moqueta_gris', ''],
  [0, 260, 200, 100, '535', 'Terraza', 'exterior', ''],
];
const c = {
  global: { menu: 'juego', muerto: false, pausa: false, mapa_actual: { zonas, segura: false, piso: 'P3' },
    perfil: { audio: { silencio: false, general: 1, efectos: 1, ambiente: 1 } } },
  room: 5, rm_inicio: 1, rm_prologo: 2, rm_final: 3, rm_piso1: 5, room_width: 1024, room_height: 640,
  snd_tlc_lluvia: 'lluvia', obj_alan: 9, c_black: 0, c_white: 1, exp: Math.exp, ln: Math.log, floor: Math.floor, ceil: Math.ceil,
  variable_global_exists: k => Object.hasOwn(c.global, k), variable_struct_exists: (s, k) => Object.hasOwn(s, k),
  is_undefined: v => v === undefined, instance_exists: o => !!o, array_length: a => a.length,
  array_push: (a, ...v) => a.push(...v), array_delete: (a, i, n) => a.splice(i, n),
  max: Math.max, min: Math.min, abs: Math.abs, round: Math.round, clamp: (v, a, b) => Math.min(b, Math.max(a, v)),
  lerp: (a, b, t) => a + (b - a) * t, random: n => azar * n, irandom_range: (a, b) => Math.round(a + (b - a) * azar),
  choose: (...v) => v[0],
  audio_play_sound_on: (em, s, loop, p, gain) => { const id = siguiente++; voces.set(id, { s, loop, gain, em, playing: true }); return id; },
  audio_sound_set_track_position: (id, t) => { voces.get(id).pos = t; },
  AudioEffectType: { LPF2: 'lpf2' }, audio_effect_create: (t, p) => ({ tipo: t, ...p }),
  audio_bus_create: () => ({ effects: [] }), audio_emitter_create: () => 77, audio_emitter_bus: (e, b) => { c.bus_del_emisor = b; },
  audio_is_playing: id => voces.get(id)?.playing, audio_stop_sound: id => { if (voces.get(id)) voces.get(id).playing = false; },
  audio_sound_gain: (id, g) => { voces.get(id).gain = g; },
  tlc_audio_ganancia: () => 1, tlc_mapa_activo: () => true,
  tlc_sonido_vol: (s, v) => sonados.push({ s, v }),
  view_camera: [0], camera_get_view_width: () => 384, camera_get_view_height: () => 216,
};
let cam = { x: 0, y: 0, objetivo: 'alan' };
Object.assign(c, { camera_set_view_target: (k, o) => cam.objetivo = o, camera_set_view_pos: (k, x, y) => { cam.x = x; cam.y = y; },
  camera_get_view_x: () => cam.x, camera_get_view_y: () => cam.y, noone: -4 });
const alan = { x: 100, y: 50 };
c.instance_find = () => alan;
c.tlc_mapa_zona_en = (d, x, y) => d.zonas.find(z => x >= z[0] && x < z[0] + z[2] && y >= z[1] && y < z[1] + z[3]);
vm.createContext(c);
vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_lluvia/scr_tlc_lluvia.gml', 'utf8'), c);
// Solo las funciones de la vista de habitación de scr_tlc_visual.
const vis = fs.readFileSync('work/scripts/scr_tlc_visual/scr_tlc_visual.gml', 'utf8');
for (const n of ['tlc_sala_es_abierta', 'tlc_vista_init', 'tlc_vista_reiniciar', 'tlc_vista_actualizar', 'tlc_camara_step', 'tlc_vista_draw_gui']) {
  const i = vis.indexOf('function ' + n + '('); assert(i >= 0, n);
  let j = vis.indexOf('{', i) + 1, nivel = 1; for (; nivel; j++) { if (vis[j] === '{') nivel++; if (vis[j] === '}') nivel--; }
  vm.runInContext(vis.slice(i, j), c);
}
const tests = []; function test(n, f) { f(); tests.push(n); }
const pasos = n => { for (let i = 0; i < n; i++) c.tlc_lluvia_step(); };
const L = () => c.global.lluvia;

test('Dentro del edificio: la grabacion suena en bucle por el emisor con el filtro paso bajo cerrado', () => {
  pasos(300); const v = voces.get(L().voz);
  assert(v && v.loop && v.s === 'lluvia' && v.em === 77, 'una voz en el emisor filtrado');
  assert(v.pos >= 0 && v.pos <= 840, 'empieza en un punto al azar de la grabacion');
  assert.equal(c.bus_del_emisor.effects[0], L().filtro); assert.equal(L().filtro.tipo, 'lpf2');
  assert(L().filtro.cutoff < 800, 'apagada tras los cristales: ' + L().filtro.cutoff);
  const n = siguiente; pasos(50); assert.equal(siguiente, n, 'no abre voces nuevas');
});
test('En la terraza (suelo exterior) el filtro se abre poco a poco y suena normal', () => {
  alan.x = 100; alan.y = 300; c.tlc_lluvia_step(); assert(L().filtro.cutoff < 1000, 'no salta de golpe');
  pasos(300); assert(L().al_aire); assert(L().filtro.cutoff > 15000); assert(voces.get(L().voz).gain > 0.8);
  alan.x = 100; alan.y = 150; pasos(300); assert(!L().al_aire); assert(L().filtro.cutoff < 800);
});
test('Sala segura y sotano: la tormenta llega mas baja; bajo tierra, sin relampago', () => {
  c.global.mapa_actual.segura = true; assert.equal(c.tlc_lluvia_filtro(), 0.55); c.global.mapa_actual.segura = false;
  c.global.mapa_actual.piso = 'S1'; assert.equal(c.tlc_lluvia_filtro(), 0.3);
  L().flash = 1; assert.equal(c.tlc_lluvia_destello(), 0); c.global.mapa_actual.piso = 'P3';
  assert(Math.abs(c.tlc_lluvia_destello() - 0.22) < 1e-9);
});
test('Trueno cercano: destello primero, doble parpadeo y el sonido despues', () => {
  azar = 0.1; sonados = []; L().espera = 1; L().flash = 0; c.tlc_lluvia_step();
  assert(L().flash > 0.9); assert.equal(sonados.length, 0, 'la luz llega antes que el sonido');
  pasos(40); assert(sonados.some(s => s.s === 'trueno_cerca'));
  assert(L().espera >= 60 * 20 && L().espera <= 60 * 50);
});
test('Trueno lejano mas suave; la pausa congela los truenos pendientes', () => {
  azar = 0.9; sonados = []; L().espera = 1; c.tlc_lluvia_step(); c.global.pausa = true; pasos(300);
  assert.equal(sonados.length, 0); c.global.pausa = false; pasos(120);
  assert(sonados.length === 1 && sonados[0].s === 'trueno_lejos' && sonados[0].v < 0.6);
});
test('Titulo: lluvia de fondo; prologo y muerte: silencio', () => {
  c.room = 1; c.global.menu = 'titulo'; pasos(300); assert(L().voz > 0); assert(L().filtro.cutoff > 15000, 'en el titulo, sin filtro');
  c.room = 2; c.global.menu = 'juego'; pasos(400); assert.equal(L().voz, -1);
  c.room = 5; c.global.muerto = true; pasos(400); assert.equal(L().voz, -1); c.global.muerto = false;
});
test('Vista de habitacion: pasillos y zonas abiertas no son habitaciones', () => {
  assert(c.tlc_sala_es_abierta(zonas[0])); assert(!c.tlc_sala_es_abierta(zonas[1]));
  assert(c.tlc_sala_es_abierta([0, 0, 1, 1, 'ASC', '', 'marmol', '']));
  c.global.mapa_actual.abiertas = ['507']; assert(c.tlc_sala_es_abierta(zonas[2])); delete c.global.mapa_actual.abiertas;
});
test('Al entrar en una sala: corte con fundido; en el umbral de la puerta se conserva la vista', () => {
  c.tlc_vista_reiniciar(); alan.x = 100; alan.y = 50; c.tlc_camara_step();
  assert.equal(c.global.sala_vista.id, ''); assert.equal(c.global.sala_vista.fundido, 0);
  alan.y = 110; c.tlc_camara_step(); assert.equal(c.global.sala_vista.id, '', 'umbral: sigue el pasillo');
  alan.y = 150; c.tlc_camara_step(); assert.equal(c.global.sala_vista.id, '501');
  assert.deepEqual(c.global.sala_vista.rect, [-16, 104, 216, 256]); assert(c.global.sala_vista.fundido > 0.8);
  assert.equal(cam.objetivo, -4, 'la camara deja de seguir sola a Alan');
});
test('Sala pequena: camara centrada en ella; sala grande: sigue a Alan sin salirse', () => {
  c.global.sala_vista.salto = true; c.tlc_camara_step();
  assert.equal(cam.x, -84, 'centrada: (0 + 216 - 384) / 2'); assert.equal(cam.y, Math.round((104 + 256 - 216) / 2));
  alan.x = 300; alan.y = 200; c.tlc_camara_step(); c.global.sala_vista.salto = true; alan.x = 800; alan.y = 400; c.tlc_camara_step();
  assert.equal(c.global.sala_vista.id, '507'); assert.equal(cam.x, 836 - 384); assert.equal(cam.y, 436 - 216);
});
test('La mascara tapa lo de fuera de la sala y nada en los pasillos', () => {
  let rects = []; Object.assign(c, { draw_set_color: () => {}, draw_set_alpha: () => {}, draw_rectangle: (...a) => rects.push(a) });
  c.global.sala_vista.fundido = 0; c.tlc_vista_draw_gui(0, 0, 1, 1, 640, 360);
  assert(rects.length >= 2, 'tapa lo de fuera');
  // v1.1: sin rendijas: los rectangulos se solapan y cubren hasta el borde de la sala con coordenadas enteras.
  assert(rects.every(r => r.slice(0, 4).every(Number.isInteger)));
  rects = []; c.global.sala_vista.rect = undefined; c.tlc_vista_draw_gui(0, 0, 1, 1, 640, 360); assert.equal(rects.length, 0);
});
test('Piso 2: el zumbido de los servidores es 1 dentro de la sala y se apaga con la distancia', () => {
  c.sqrt = Math.sqrt;
  const antes = c.global.mapa_actual;
  c.global.mapa_actual = { zonas: [[320, 432, 400, 128, 'SRV', 'Sala de servidores', 'rejilla', '']], segura: false, piso: 'P4' };
  assert.equal(c.tlc_zumbido_factor(500, 500, 64), 1);
  assert(Math.abs(c.tlc_zumbido_factor(500, 432 - 32, 64) - 0.5) < 1e-9, 'a medio margen, la mitad');
  assert.equal(c.tlc_zumbido_factor(500, 300, 64), 0); assert.equal(c.tlc_zumbido_factor(500, 420, 0), 0, 'margen 0: solo dentro');
  c.global.mapa_actual = antes;
});
test('Piso 1: las luces con sensor se encienden al caminar cerca, no con sigilo, y se apagan solas', () => {
  Object.assign(c, { room_get_name: () => 'rm_piso1', array_create: (n, v) => new Array(n).fill(v), point_distance: (x1, y1, x2, y2) => Math.hypot(x2 - x1, y2 - y1) });
  const antes = c.global.mapa_actual; c.global.pausa = false;
  c.global.mapa_actual = { zonas: [], segura: false, piso: 'P3', luces: [[100, 100, 80, 'sensor'], [0, 0, 50, 'piloto']] };
  delete c.global.sensores; alan.x = 100; alan.y = 100;
  for (let i = 0; i < 20; i++) c.tlc_sensor_step();
  assert.equal(c.tlc_sensor_nivel(0), 0, 'quieto: a oscuras');
  for (let i = 0; i < 20; i++) { alan.x += 0.9; c.tlc_sensor_step(); }
  assert.equal(c.tlc_sensor_nivel(0), 0, 'con sigilo (0,9 px) no se dispara');
  for (let i = 0; i < 10; i++) { alan.x += 1.7; c.tlc_sensor_step(); }
  assert(c.tlc_sensor_nivel(0) > 0.9, 'caminando, se enciende'); assert(c.tlc_sensor_factor(alan.x, alan.y) > 0.9);
  assert.equal(c.tlc_sensor_nivel(1), 0, 'los pilotos no son sensores'); assert.equal(c.tlc_sensor_factor(400, 400), 0, 'lejos, no ilumina');
  for (let i = 0; i < 140; i++) c.tlc_sensor_step(); assert(c.tlc_sensor_nivel(0) > 0.9, 'sigue encendida unos segundos');
  for (let i = 0; i < 80; i++) c.tlc_sensor_step(); assert.equal(c.tlc_sensor_nivel(0), 0, 'y se apaga sola');
  c.global.mapa_actual = antes;
});
test('Ambiente: lluvia mas fuerte junto a la fachada del lobby, goteo en el parqueadero y clic de los sensores', () => {
  const antes = c.global.mapa_actual, sq = c.sqrt; c.sqrt = Math.sqrt;
  c.global.mapa_actual = { zonas: [], segura: false, piso: 'PB', muebles: [[320, 752, 400, 16, 'fachada', true]] };
  alan.x = 500; alan.y = 740; assert.equal(c.tlc_lluvia_fachada(alan), 1, 'pegado al cristal');
  alan.y = 740 - 100; const medio = c.tlc_lluvia_fachada(alan); assert(medio > 0 && medio < 1, 'a 6 baldosas, a medias');
  alan.y = 300; assert.equal(c.tlc_lluvia_fachada(alan), 0, 'lejos, como en cualquier sala');
  // Goteo: solo en el parqueadero, cada 1,5 a 6 s.
  sonados = []; c.rm_sotano = 77; c.room = 77; c.global.menu = 'juego'; c.global.pausa = false; delete c.global.goteo;
  for (let i = 0; i < 60 * 20; i++) c.tlc_goteo_step();
  const gotas = sonados.filter(s => s.s === 'gota').length; assert(gotas >= 3 && gotas <= 14, 'gotas: ' + gotas);
  c.room = 5; sonados = []; for (let i = 0; i < 60 * 20; i++) c.tlc_goteo_step(); assert.equal(sonados.length, 0, 'fuera del sotano, nada');
  // Sensor: el clic suena al encenderse, no mientras sigue encendida.
  c.global.mapa_actual = { zonas: [], segura: false, piso: 'P1', luces: [[100, 100, 80, 'sensor']] };
  delete c.global.sensores; alan.x = 100; alan.y = 100; c.tlc_sensor_step(); sonados = [];
  for (let i = 0; i < 30; i++) { alan.x += 1.7; c.tlc_sensor_step(); }
  assert.equal(sonados.filter(s => s.s === 'sensor_clic').length, 1, 'un solo clic al encenderse');
  c.global.mapa_actual = antes; c.sqrt = sq;
});
console.log(JSON.stringify({ passed: tests.length, type: 'GML real de la tormenta y la vista de habitacion con simulaciones; no GameMaker', tests }, null, 1));

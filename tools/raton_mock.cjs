// v1.1: ratón simulado para las pruebas (scr_tlc_raton real). raton(c) lo instala en un contexto vm y devuelve
// el estado que la prueba mueve: {x, y, clic, derecho}. Por defecto el ratón está fuera de la pantalla y sin clic.
const fs = require('fs'), vm = require('vm');
module.exports = function raton(c) {
  const r = { x: -1, y: -1, clic: false, derecho: false };
  // Solo lo que el contexto no trae ya (algunas pruebas simulan su propio botón del ratón).
  const def = (k, v) => { if (!(k in c)) c[k] = v; };
  def('mb_left', 1); def('mb_right', 2);
  def('device_mouse_x_to_gui', () => r.x); def('device_mouse_y_to_gui', () => r.y);
  def('mouse_check_button_pressed', b => (b === c.mb_left ? r.clic : b === c.mb_right ? r.derecho : false));
  def('mouse_wheel_up', () => !!r.rueda_arriba); def('mouse_wheel_down', () => !!r.rueda_abajo);
  def('display_get_gui_width', () => 640); def('display_get_gui_height', () => 360);
  def('floor', Math.floor); def('min', Math.min); def('max', Math.max);
  def('clamp', (v, l, h) => Math.max(l, Math.min(h, v)));
  def('is_struct', v => v !== null && typeof v === 'object' && !Array.isArray(v));
  if (!c.variable_global_exists) c.variable_global_exists = k => Object.hasOwn(c.global, k);
  vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_raton/scr_tlc_raton.gml', 'utf8'), c);
  // Un fotograma con el ratón en (x, y): actualiza «movido» como hace el Begin Step.
  r.mover = (x, y) => { r.x = x; r.y = y; c.tlc_raton_actualizar(); };
  return r;
};

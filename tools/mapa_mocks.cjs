// Mocks del runtime del mapa v2 (scr_tlc_mapa) para los arneses antiguos.
// Simulan una room del mapa antiguo: ningún mapa activo, refugios rm_security/rm_recepcion.
// Solo se definen si el arnés no aporta su propia versión. NO es GameMaker.
module.exports = function (c) {
 if (!c.tlc_raton_lista) c.raton = require('./raton_mock.cjs')(c);   // v1.1: el raton en la interfaz
  const def = (k, v) => { if (!(k in c)) c[k] = v; };
  def('rm_piso3', 900); def('rm_piso3_segura', 901); def('rm_sotano', 902);
  def('tlc_mapa_salas', () => ['rm_piso3', 'rm_piso3_segura']);
  def('tlc_mapa_es_nombre', n => n === 'rm_piso3' || n === 'rm_piso3_segura');
  def('tlc_mapa_activo', () => false);
  def('tlc_mapa_segura', () => false);
  def('tlc_mapa_draw', () => false);
  def('tlc_mapa_get', () => undefined);
  def('tlc_mapa_tam', () => [640, 352]);
  def('tlc_mapa_cargar', () => {});
  def('tlc_mapa_spawn', () => {});
  def('tlc_mapa_registrar_zona', () => {});
  def('tlc_mapa_luces', () => {});
  def('tlc_mapa_resplandor', () => {});
  def('tlc_monumento_faltan', () => 'RED (P4), DATOS (P3), LOGICA (P2)');
  def('tlc_sala_guardado_valida', n => n === 'rm_security' || n === 'rm_recepcion');
  def('tlc_elemento_oculto_visible', o => (c.tlc_f2_hidden_visible ? c.tlc_f2_hidden_visible(o) : false));
  // Nombres de room a partir de las constantes numéricas que define cada arnés.
  def('room_get_name', r => (typeof r === 'string' ? r : Object.keys(c).find(k => k.startsWith('rm_') && c[k] === r)));
  def('asset_get_index', n => (n in c ? c[n] : -1));
  def('is_ptr', v => typeof v === 'symbol');
};

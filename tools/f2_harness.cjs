const fs=require('fs'),vm=require('vm');
module.exports=function(c,names=['tlc_f2_rooms','tlc_f2_labels','tlc_f2_room_index','tlc_f2_extra']){
 if (!c.tlc_raton_lista) c.raton = require('./raton_mock.cjs')(c);   // v1.1: el raton en la interfaz
 const text=fs.readFileSync('work/scripts/scr_tlc_fase2/scr_tlc_fase2.gml','utf8');
 c.array_length ||= a=>a.length;c.array_push ||= (a,...v)=>a.push(...v);
 for(const name of names){
  const start=text.indexOf('function '+name+'(');if(start<0)throw Error(name);
  let i=text.indexOf('{',start)+1,level=1,quote=null;
  for(;level;i++){const ch=text[i];if(quote){if(ch==='\\'){i++;continue;}if(ch===quote)quote=null;continue;}if(ch==='"'||ch==="'"){quote=ch;continue;}if(ch==='{')level++;if(ch==='}')level--;}
  vm.runInContext(text.slice(start,i).replace(/\bmod\b/g,'%'),c);
 }
};

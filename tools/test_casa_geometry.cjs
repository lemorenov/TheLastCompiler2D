const fs=require('fs'),vm=require('vm'),assert=require('assert');
const c={array_length:a=>a.length,point_distance:(x,y,a,b)=>Math.hypot(x-a,y-b)};
vm.createContext(c);vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_casa/scr_tlc_casa.gml','utf8').replace(/\bmod\b/g,'%').replace(/\bdiv\b/g,'/'),c);
const start=c.tlc_casa_iniciar();assert(c.tlc_casa_libre(start.x,start.y));
const queue=[[start.x,start.y]],seen=new Set([start.x+','+start.y]);
for(let i=0;i<queue.length;i++){const [x,y]=queue[i];for(const [dx,dy]of [[2,0],[-2,0],[0,2],[0,-2]]){const xx=x+dx,yy=y+dy,k=xx+','+yy;if(!seen.has(k)&&c.tlc_casa_libre(xx,yy)){seen.add(k);queue.push([xx,yy]);}}}
const reachable={};for(const [x,y]of queue){const k=c.tlc_casa_objetivo({...start,x,y});if(k&&!reachable[k])reachable[k]=[x,y];}
for(const name of ['sofia','cafe','llaves','salida'])assert(reachable[name],name);
for(const [x,y]of [[100,130],[400,96],[336,188],[96,234],[416,160]])assert(!c.tlc_casa_libre(x,y));
console.log(JSON.stringify({type:'Feet-mask BFS on actual GML geometry; not engine',passed:10,cells:seen.size,tests:['Spawn walkable','Sofia reachable','Coffee reachable','Keys reachable','Exit reachable','Sofa solid','Kitchen solid','Table solid','Side table solid','Sofia footprint solid'],interaction_examples:reachable},null,2));

const fs=require('fs'),vm=require('vm'),assert=require('assert');
const c={array_length:a=>a.length,point_distance:(x,y,a,b)=>Math.hypot(x-a,y-b)};
vm.createContext(c);vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_lobby/scr_tlc_lobby.gml','utf8').replace(/\bmod\b/g,'%').replace(/\bdiv\b/g,'/'),c);
const start=c.tlc_lobby_iniciar();assert(c.tlc_lobby_libre(start.x,start.y));
const queue=[[start.x,start.y]],seen=new Set([start.x+','+start.y]);
for(let i=0;i<queue.length;i++){const [x,y]=queue[i];for(const [dx,dy]of [[2,0],[-2,0],[0,2],[0,-2]]){const xx=x+dx,yy=y+dy,k=xx+','+yy;if(!seen.has(k)&&c.tlc_lobby_libre(xx,yy)){seen.add(k);queue.push([xx,yy]);}}}
const reachable={};for(const [x,y]of queue){const k=c.tlc_lobby_objetivo({...start,x,y});if(k&&!reachable[k])reachable[k]=[x,y];}
for(const name of ['leo','aviso','recepcion','ascensor'])assert(reachable[name],name);
for(const [x,y]of [[100,130],[460,128],[268,204],[328,180]])assert(!c.tlc_lobby_libre(x,y));
console.log(JSON.stringify({type:'Feet-mask BFS on actual GML geometry; not engine',passed:9,cells:seen.size,tests:['Spawn walkable','Leo reachable','Notice reachable','Reception reachable','Elevator reachable','Sofa solid','Counter solid','Table solid','Leo footprint solid'],interaction_examples:reachable},null,2));

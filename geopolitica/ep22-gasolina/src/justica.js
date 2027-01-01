// desenhos centrados em 0,0. Bonecos genericos, ninguem real.
import {gente} from './jogo.js';import {terno} from './natal.js';
const tx=(s,x,y,f,c='#2b0412')=>`<text x="${x}" y="${y}" font-size="${f}" fill="${c}" stroke="none">${s}</text>`;
export const nome=(s,w=300)=>`<rect x="${-w/2}" y="-44" width="${w}" height="88" rx="12" fill="#140a06" stroke="#ffc400" stroke-width="8"/>${tx(s,0,24,66,'#fff')}`;
export const doc=(a,l,c='#1f5fb0')=>`<rect x="-300" y="-260" width="600" height="520" rx="18" fill="#fff3cf"/>${tx(a,0,-150,100,c)}<path d="M-250-110H250" stroke-width="8"/>${l.map((s,i)=>tx(s,0,-5+i*98,80)).join('')}`;
export const dama=`<path d="M-104-70Q-120-196 0-196Q120-196 104-70L112 20Q60 40 60 20H-60Q-60 40-112 20Z" fill="#5a2a14"/>${gente(1)}`;
export const pres=`${terno('#2b3350')}<path d="M-84 40L-40 26L104 146L92 170H70Z" fill="#1e9b45" stroke-width="7"/><path d="M-66 34L98 158" stroke="#ffd21f" stroke-width="13"/>`;
export const autor=i=>terno(i?'#6b5a48':'#1f5fb0').replaceAll('#8a8594',i?'#1c1210':'#3a2213');
export const pasta=(a,b)=>`<path d="M-300-190H-90L-50-140H300V210H-300Z" fill="#ffc400"/><path d="M-300-100H300V210H-300Z" fill="#ffd95a"/>${tx(a,0,20,92,'#7a2a00')}${tx(b,0,130,92,'#7a2a00')}`;
export const carimbada=s=>`<g transform="rotate(-12)"><rect x="-300" y="-84" width="600" height="168" rx="18" fill="#fff" fill-opacity=".92" stroke="#1e9b45" stroke-width="18"/>${tx(s,0,46,124,'#1e9b45')}</g>`;
export const palanque=`<path d="M-170-40H170L140 200H-140Z" fill="#a9683a"/><path d="M-200-80H200V-30H-200Z" fill="#8a5527"/><path d="M-40-80Q-50-150 0-170" fill="none" stroke-width="14"/><circle cx="8" cy="-176" r="26" fill="#2b3350"/>`;
export const zero=`<rect x="-300" y="-120" width="600" height="240" rx="24" fill="#140a06" stroke="#ffc400" stroke-width="12"/>${tx('SALÁRIO',0,-20,84,'#fff')}${tx('R$ 0',0,92,110,'#ffc400')}`;

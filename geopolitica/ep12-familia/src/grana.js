// desenhos do ep. 10, centrados em 0,0. Governador generico, sem rosto de ninguem real.
import {ze} from './escola.js';
const tx=(s,x,y,f,c='#2b0412')=>`<text x="${x}" y="${y}" font-size="${f}" fill="${c}" stroke="none">${s}</text>`;
export const gov=`${ze.replace('#ffc400','#2b3350').replace('#3a2213','#8a8594')}<path d="M-34 26L0 74L34 26Z" fill="#fff"/><path d="M-12 50H12L18 120L0 144L-18 120Z" fill="#c4123a" stroke-width="7"/><path d="M-84 40L-40 26L104 146L92 170H70Z" fill="#1e9b45" stroke-width="7"/><path d="M-66 34L98 158" stroke="#ffd21f" stroke-width="13"/>`;
export const maco=`<rect x="-120" y="-58" width="240" height="116" rx="8" fill="#5fb86a"/><path d="M-120-30H120M-120-4H120M-120 24H120" stroke="#2f7a3c" stroke-width="5"/><rect x="-40" y="-58" width="80" height="116" fill="#fff3cf" stroke-width="8"/>${tx('R$',0,20,54,'#2f7a3c')}`;
export const monte=n=>{let o='',k=0;for(let l=0;l<6;l++)for(let i=0;i<6-l;i++){if(k++>=n)break;o+=`<g transform="translate(${(i-(5-l)/2)*150} ${210-l*76}) scale(.62)">${maco}</g>`}return o};
export const folhinha=(a,b)=>`<rect x="-190" y="-170" width="380" height="360" rx="18" fill="#fff3cf"/><path d="M-190-80V-150q0-20 20-20H170q20 0 20 20V-80Z" fill="#c4123a"/><path d="M-100-206V-140M100-206V-140" stroke-width="22"/>${tx(a,0,-98,60,'#fff')}${tx(b,0,90,170)}`;
export const distintivo=`<path d="M0-190L46-110L140-140L132-44L200 10L124 60L130 150L40 134L0 200L-40 134L-130 150L-124 60L-200 10L-132-44L-140-140L-46-110Z" fill="#ffc400"/><circle r="92" fill="#2b3350"/>${tx('POLÍCIA',0,-4,50,'#fff')}${tx('CIVIL',0,50,50,'#ffc400')}`;
export const racao=`<path d="M-130-180H130L150 190H-150Z" fill="#c4123a"/><path d="M-130-180L-110-216H110L130-180Z" fill="#8e0d28"/><ellipse cy="10" rx="104" ry="92" fill="#fff3cf"/>${tx('RAÇÃO',0,0,72,'#c4123a')}${tx('AU AU',0,64,60)}`;
export const sim=`<rect x="-70" y="-44" width="140" height="88" rx="12" fill="#3fbf6a"/>${tx('SIM',0,26,72,'#fff')}`;
export const contra=`<path d="M-120-120L120 120M120-120L-120 120" stroke-width="64"/><path d="M-120-120L120 120M120-120L-120 120" stroke="#e2304f" stroke-width="42"/>`;

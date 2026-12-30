// desenhos centrados em 0,0
import {gente} from './jogo.js';import {terno} from './natal.js';
const tx=(s,x,y,f,c='#2b0412')=>`<text x="${x}" y="${y}" font-size="${f}" fill="${c}" stroke="none">${s}</text>`;
export const aviao=`<path d="M-330-30L-390-170H-310L-230-50Z" fill="#1f5fb0"/><path d="M-350-20Q-330-70-200-70H220Q340-66 380 10Q340 66 200 66H-180Q-320 60-350-20Z" fill="#fff"/><path d="M290-40Q340-20 352 2H284Z" fill="#9fd8ff" stroke-width="7"/>${[-190,-120,-50,20,90,160,230].map(x=>`<rect x="${x-18}" y="-38" width="36" height="42" rx="12" fill="#9fd8ff" stroke-width="7"/>`).join('')}<path d="M-60 24H90L-60 180H-140Z" fill="#1f5fb0"/>`;
export const copo=`<path d="M-90-120H90L66 140H-66Z" fill="#ffd95a"/><path d="M-100-120Q-110-180-50-170Q-20-210 30-176Q100-190 100-120Z" fill="#fff"/><path d="M84-70Q170-70 156 20Q146 70 72 66" fill="none" stroke-width="22"/>`;
export const biscoito=`<circle r="130" fill="#d9964a"/>${[[-50,-50],[40,-60],[60,30],[-20,20],[-70,50],[10,90]].map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="17" fill="#5a2a14" stroke="none"/>`).join('')}`;
export const passageiro=gente(2);
export const pf=`${terno('#1c1f2b')}<path d="M-96-96Q-90-190 0-190Q90-190 96-96Z" fill="#1c1f2b"/><path d="M-110-92H130" stroke-width="22"/>${tx('PF',0,-116,58,'#ffc400')}`;
export const balao=(s,c='#c4123a',f=110)=>`<path d="M-250-120H250V90H-60L-130 180L-140 90H-250Z" fill="#fff"/>${tx(s,0,30,f,c)}`;
export const porta=`<rect x="-150" y="-220" width="300" height="440" rx="60" fill="#e8edf5"/><rect x="-60" y="-140" width="120" height="110" rx="36" fill="#9fd8ff"/><path d="M60 60H110" stroke-width="20"/>`;
export const seta=`<path d="M-160-50H40V-130L190 0L40 130V50H-160Z" fill="#1e9b45"/>`;

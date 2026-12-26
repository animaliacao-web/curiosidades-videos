// thumb do ep. 1: entra no fim do script de src/video.html e troca o renderFrame
window.renderFrame=()=>{
  view(735,1050,.8);relevo(1.25,0);U.uO.value=0;R.render(sc,cam);
  const navio=`<path d="M-250 20H270L215 125H-190Z" fill="#8d9bb0"/><path d="M-228 62H250L232 95H-210Z" fill="#c4123a" stroke="none"/><path d="M-120 20V-50H130V20Z" fill="#dfe6ef"/><path d="M-60-50V-110H70V-50Z" fill="#fff"/><path d="M5-110V-200" fill="none"/><path d="M5-200H95V-140H5Z" fill="#e2304f"/><path d="M5-180H95V-160H5Z" fill="#ffc400" stroke="none"/><path d="M5-160H95V-140H5Z" fill="#2f7d4b" stroke="none"/><path d="M5-200H95V-140H5Z" fill="none"/><path d="M130-10H215" stroke-width="22"/><g fill="#1d4fa8"><circle cx="-75" cy="-14" r="17"/><circle cx="-10" cy="-14" r="17"/><circle cx="55" cy="-14" r="17"/></g>`;
  const T=(s,x,y,fs,c,r)=>`<text class="t" transform="translate(${x} ${y}) rotate(${r})" font-size="${fs}" stroke-width="${fs*.2}" fill="${c}" filter="url(#s)">${s}</text>`;
  $('#mapa').innerHTML=cart(1270,625,1.25,1,-8)+navio+'</g>'+T('MARINHA',1260,225,225,'#fff',-3)+T('SEM MAR?!',1235,985,200,'#ffc400',-3);
  for(const k of['pom','cri'])E[k].style.display='none';E.car.style.display='';
  $('.rabo',E.car).style.display='none';tf(E.car,360,770,1.95,-5,1,1);$('.boca',E.car).setAttribute('transform','translate(0 -6) scale(1 1.6) translate(0 6)');$('.pup',E.car).setAttribute('transform','translate(13 2)');
  $('#selo').innerHTML='';$('#bal').innerHTML='';w.style.transform='';
};

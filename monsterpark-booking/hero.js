// 맨 위 포스터: 옆으로 넘기면 11종이 돌아가며 나온다. 가운데 포스터를 누르면 그 수업으로 간다
{
  const L=[['eevee','이브이 스노우돔'],['lamp','피카츄 무드등'],['tree','이상해씨 크리스마스 트리'],['piplup','팽도리 스노우돔'],['wreath','포켓몬 크리스마스 리스'],['ditto','메타몽 섬'],['terra','포켓몬 테라리움'],['card','나만의 포켓몬 카드'],['pressed','포켓몬카드 압화'],['manbo','이끼만보'],['pot','이상해씨 화분']];
  const F=document.querySelector('.hero figure'),N=L.length;
  if(F){
    const mk=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e};
    const S=mk('div','hs'),name=mk('b','hn'),nav=mk('div','hv'),prev=mk('button','','‹'),next=mk('button','','›'),mid=mk('div','hm'),no=mk('span','hc');
    prev.type=next.type='button';prev.setAttribute('aria-label','이전 포스터');next.setAttribute('aria-label','다음 포스터');mid.setAttribute('aria-live','polite');
    const A=L.map(([k,n])=>{const a=mk('a');a.href='#c-'+k;a.draggable=false;const i=new Image(540,670);i.alt=n+' 포스터';i.draggable=false;i.dataset.src=`posters/s_${k}.webp`;a.append(i);S.append(a);return a});
    mid.append(name,no);nav.append(prev,mid,next);F.classList.add('spin');F.replaceChildren(S,nav);
    const near=x=>((x%N)+N)%N;let pos=0,raf=0,drag=null,moved=false;
    const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
    function paint(){const c=near(Math.round(pos));
      A.forEach((a,i)=>{let d=near(i-pos);if(d>N/2)d-=N;const m=Math.abs(d),im=a.firstChild;
        if(m<3&&im.dataset.src){im.src=im.dataset.src;delete im.dataset.src}
        a.style.transform=`translateX(${d*46}%) translateY(${Math.min(m,2)*5}%) rotate(${d*8}deg) scale(${1-Math.min(m,2)*.13})`;
        a.style.zIndex=20-Math.round(m*4);a.style.visibility=m>1.6?'hidden':'visible';a.style.opacity=m>1?Math.max(0,1-(m-1)/.6):1;
        a.tabIndex=i===c?0:-1;a.setAttribute('aria-hidden',i!==c)});
      if(name.textContent!==L[c][1]){name.textContent=L[c][1];no.textContent=`${c+1} / ${N}`}}
    function to(t){cancelAnimationFrame(raf);if(calm){pos=t;return paint()}const s=pos,b=performance.now();
      const f=n=>{const k=Math.min(1,(n-b)/320);pos=s+(t-s)*(1-(1-k)**3);if(k===1)pos=near(t);paint();if(k<1)raf=requestAnimationFrame(f)};raf=requestAnimationFrame(f)}
    let goal=null;const step=n=>{goal=Math.round(pos)+n;to(goal)};
    prev.onclick=()=>step(-1);next.onclick=()=>step(1);
    S.addEventListener('pointerdown',e=>{if(e.button)return;cancelAnimationFrame(raf);drag={id:e.pointerId,x:e.clientX,p:pos,t:e.timeStamp,w:S.clientWidth*.32};moved=false});
    addEventListener('pointermove',e=>{if(!drag||e.pointerId!==drag.id)return;const dx=e.clientX-drag.x;if(!moved&&Math.abs(dx)<6)return;
      if(!moved){moved=true;try{S.setPointerCapture(e.pointerId)}catch{}}pos=drag.p-dx/drag.w;paint()});
    const end=e=>{if(!drag||e.pointerId!==drag.id)return;const dx=e.clientX-drag.x,q=e.timeStamp-drag.t<350&&Math.abs(dx)>24,p=drag.p;drag=null;
      to(q&&e.type==='pointerup'&&Math.abs(pos-p)<.6?Math.round(p)-Math.sign(dx):Math.round(pos));setTimeout(()=>{moved=false},60)};
    addEventListener('pointerup',end);addEventListener('pointercancel',end);
    // 끌다가 놓은 것은 누른 것으로 치지 않는다. 옆 포스터를 누르면 가운데로 온다
    S.addEventListener('click',e=>{const a=e.target.closest('a');if(!a&&!moved)return;if(moved||!a){e.preventDefault();e.stopPropagation();return}
      let d=near(A.indexOf(a)-pos);if(d>N/2)d-=N;if(Math.abs(d)>.5){e.preventDefault();to(Math.round(pos+d))}},true);
    let wt=0;S.addEventListener('wheel',e=>{if(Math.abs(e.deltaX)<=Math.abs(e.deltaY)||Math.abs(e.deltaX)<8)return;e.preventDefault();if(e.timeStamp-wt<380)return;wt=e.timeStamp;step(Math.sign(e.deltaX))},{passive:false});
    paint();
  }
}

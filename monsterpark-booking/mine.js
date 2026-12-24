// 내 예약 확인: 성함과 전화번호가 둘 다 맞을 때만 예약 서버가 날짜·시간·수업을 알려 준다
{
  const $=i=>document.getElementById(i),W='일월화수목금토';
  const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;e.textContent=x||'';return e};
  const when=t=>{const h=+t.slice(0,2),m=+t.slice(3);return `${h<12?'오전':'오후'} ${h%12||12}시${m?` ${m}분`:''}`};
  const MSG={none:'예약을 찾지 못했어요. 예약할 때 적은 성함과 전화번호가 맞는지 확인해 주세요. 네이버에서만 예약하셨다면 여기에는 나오지 않아요.',locked:'여러 번 맞지 않아 잠시 잠겼어요. 10분 뒤에 다시 해 주세요.',input:'성함과 전화번호를 확인해 주세요.'};
  $('mineForm').addEventListener('submit',async e=>{e.preventDefault();
    const name=$('mName').value.trim(),tel=$('mTel').value.replace(/\D/g,'');$('mList').replaceChildren();
    $('mErr').textContent=!name?'예약자 성함을 적어 주세요.':!/^0\d{8,10}$/.test(tel)?'전화번호를 확인해 주세요. (예: 010-1234-5678)':'';if($('mErr').textContent)return;
    $('mBtn').disabled=true;$('mBtn').textContent='찾는 중…';let r=null;
    try{r=await(await fetch(window.BOOK_URL,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({mine:{name,tel}})})).json()}catch{}
    $('mBtn').disabled=false;$('mBtn').textContent='내 예약 보기';
    if(!r||!r.ok||!Array.isArray(r.list)){$('mErr').textContent=MSG[r&&r.code]||'지금은 예약을 불러오지 못했어요. 잠시 뒤 다시 하거나 문자로 물어봐 주세요.';return}
    $('mList').append(el('p','mh',`${name}님, 예약 ${r.list.length}건이 있어요`),...r.list.map(x=>{const d=new Date(x.date+'T00:00:00Z'),c=el('div','mc');
      c.append(el('b','',`${d.getUTCMonth()+1}월 ${d.getUTCDate()}일 (${W[d.getUTCDay()]})`),el('strong','',when(x.time)));
      if(x.cls)c.append(el('span','',x.cls));if(x.people)c.append(el('span','','인원 '+x.people));return c}),
      el('p','mn','바꾸고 싶으면 문자나 전화로 알려 주세요.'));
    $('mList').scrollIntoView({behavior:'smooth',block:'nearest'})})
}

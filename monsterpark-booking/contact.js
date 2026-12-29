// 전화·문자 문의. 번호는 여기 한 곳만 고치면 두 페이지에 같이 바뀐다. 비우면 버튼이 안 나온다. (공개 저장소라 번호는 비워 둠. 사이트에 올리는 묶음에만 적는다)
{
  const TEL='';
  if(/^0\d{8,10}$/.test(TEL)){
    const guest=/book/.test(location.pathname),show=TEL.replace(/^(\d{3})(\d+)(\d{4})$/,'$1-$2-$3'),phone=matchMedia('(pointer:coarse)').matches;
    const body=encodeURIComponent(guest?'[몬스터파크 예약 문의]\n':'[몬스터파크 체험단 문의]\n'),sms='sms:'+TEL+(/iPhone|iPad|iPod/.test(navigator.userAgent)?'&':'?')+'body='+body;
    const a=(c,href,t,label)=>{const e=document.createElement('a');e.className=c;e.href=href;e.textContent=t;if(label)e.setAttribute('aria-label',label);return e};
    // 맨 아래 문의 칸
    const end=[...document.querySelectorAll('a.btnlink[href*="ig.me"]')].pop();
    if(end){
      end.before(a('btnlink','tel:'+TEL,'📞 '+(phone?'전화하기':show),show+' 전화하기'),...(phone?[a('btnlink',sms,'💬 문자 문의',show+' 문자 문의')]:[]));
      const p=[...end.parentElement.querySelectorAll('p')].find(x=>x.classList.contains(guest?'gs':'rv')&&/물어봐/.test(x.textContent));
      if(p)p.textContent=p.textContent.replace('인스타 DM으로','전화, 문자, 인스타 DM으로');
    }
    // 신청 뒤 안내 칸에도 문자 버튼
    if(phone)document.querySelectorAll('.dl a[href*="ig.me"]').forEach(x=>x.after(a('sub',sms,'💬 문자 문의')));
    // 폰에서는 화면 아래에 계속 보인다. 글자를 적는 동안은 숨긴다
    if(phone){
      const n=document.createElement('nav');n.id='call';n.setAttribute('aria-label','전화·문자 문의');
      n.append(a('c1','tel:'+TEL,'📞 전화하기',show+' 전화하기'),a('c2',sms,'💬 문자 문의',show+' 문자 문의'));
      document.body.append(n);document.body.classList.add('hascall');
      const typing=()=>{n.hidden=!!document.activeElement?.matches?.('textarea,input:not([type=checkbox]):not([type=radio])')};
      document.addEventListener('focusin',typing);document.addEventListener('focusout',()=>setTimeout(typing,150));
    }
  }
}

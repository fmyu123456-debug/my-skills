/* richcopy.js — 복붙 페이지의 '글 조각'을 네이버 에디터에 서식째 붙도록 바꾼다 (2026-12-10 대표 요청: 가독성).
   쓰는 법: 복붙 페이지 body 맨 끝에 이 파일을 script 태그로 넣는다. 그 앞에 window.RICH_THEME='#테마색' 한 줄을 둔다(없으면 초록).
   글 조각을 복사하면 text/plain(예비)과 text/html(서식) 두 가지가 같이 클립보드에 들어간다.
   서식 규칙(글은 그대로, 모양만):
   - '📍 위치: …'처럼 이모지+이름표+콜론 줄 = 이름표만 굵게
   - 이모지로 시작하는 짧은 줄 = 소제목: 19px 굵게 + 테마색
   - 📌 요약·정리 소제목: 노란 형광 배경
   - 소제목 바로 다음 첫 문장(두괄식 답): 굵게
   - Q./Q1. 줄: 굵게 테마색 / ⚠️·주의 줄: 빨강 굵게
   - 가격(숫자+원)·시간(약 n시간) : 굵게
   - '(할 일)' 줄: 빨강 굵게(붙여넣은 뒤 지울 칸이라는 표시)
   - # 태그 줄·출처(📚, (사진: ...)) 줄: 작은 회색 */
(function(){
  if (window.__richcopy) return; window.__richcopy = true;
  var THEME = window.RICH_THEME || '#2e7d32';
  function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
  var EMOJI = /^(\p{Extended_Pictographic}|[☀-➿])/u;
  function inline(s){
    s = esc(s);
    s = s.replace(/(https?:\/\/[^\s<]+)/g,'<a href="$1">$1</a>');
    s = s.replace(/((?:약\s?)?\d{1,3}(?:,\d{3})+원(?:~)?|\d+원(?:~)?)/g,'<b>$1</b>');
    s = s.replace(/(약\s?\d+(?:\.\d+)?시간(?:\s?\d+분)?(?:\s?정도)?)/g,'<b>$1</b>');
    return s;
  }
  function P(inner, style){return '<p style="margin:0 0 4px 0;'+(style||'')+'">'+(inner||'<br>')+'</p>';}
  function toHtml(text){
    var lines = String(text).split('\n'), out = [], boldNext = false;
    for (var i=0;i<lines.length;i++){
      var L = lines[i], t = L.trim();
      if (!t){ out.push(P('')); continue; }
      if (/^\(할 일\)/.test(t)){ out.push(P('<b>'+inline(t)+'</b>','color:#e53935;')); continue; }
      if (/^#\S/.test(t) || /^📚/.test(t) || /^\(사진[:：]/.test(t) || /^이미지[:：]/.test(t) || /^\(\d{4}년/.test(t)){
        out.push(P('<span style="font-size:13px;color:#888888;">'+inline(t)+'</span>')); continue; }
      var kv = t.match(/^(\S+\s?[^:：]{1,14}[:：])\s?(.*)$/);
      if (kv && EMOJI.test(t)){ out.push(P('<b>'+inline(kv[1])+'</b> '+inline(kv[2]))); boldNext=false; continue; }
      if (EMOJI.test(t) && t.length <= 45 && !/[.。]$/.test(t)){
        var hl = /^📌/.test(t) ? 'background-color:#fff59d;' : '';
        out.push(P('<b><span style="font-size:19px;color:'+THEME+';'+hl+'">'+inline(t)+'</span></b>','margin-top:8px;'));
        boldNext = true; continue;
      }
      if (/^(⚠️|⚠|❗|주의)/.test(t)){ out.push(P('<b>'+inline(t)+'</b>','color:#e53935;')); continue; }
      if (/^Q\d*[.)]/.test(t)){ out.push(P('<b><span style="color:'+THEME+';">'+inline(t)+'</span></b>')); continue; }
      if (boldNext && !/^([•·\-]|\d+[.)]|A[.)])/.test(t)){
        var m = t.match(/^(.+?[.!?요다])(\s|$)/);
        if (m){ out.push(P('<b>'+inline(m[1])+'</b>'+inline(t.slice(m[1].length)))); boldNext=false; continue; }
      }
      boldNext = false;
      out.push(P(inline(t)));
    }
    return '<div style="font-size:16px;line-height:1.8;">'+out.join('')+'</div>';
  }
  window.richcopyToHtml = toHtml;
  if (!navigator.clipboard || !window.ClipboardItem) return;
  var origWrite = navigator.clipboard.write ? navigator.clipboard.write.bind(navigator.clipboard) : null;
  var origWriteText = navigator.clipboard.writeText ? navigator.clipboard.writeText.bind(navigator.clipboard) : null;
  function rich(s){
    return new ClipboardItem({'text/plain':new Blob([s],{type:'text/plain'}),'text/html':new Blob([toHtml(s)],{type:'text/html'})});
  }
  // 제목·태그 한 줄은 그대로, 여러 줄 글 조각만 서식
  navigator.clipboard.writeText = function(s){
    if (origWrite && /\n/.test(s)) return origWrite([rich(s)]).catch(function(){return origWriteText(s);});
    return origWriteText(s);
  };
  if (origWrite) navigator.clipboard.write = function(items){
    try{
      if (items && items.length===1 && items[0].types && items[0].types.indexOf('text/plain')>=0 && items[0].types.indexOf('image/png')<0){
        return items[0].getType('text/plain').then(function(b){return b.text();}).then(function(s){
          return /\n/.test(s) ? origWrite([rich(s)]) : origWrite(items);
        });
      }
    }catch(e){}
    return origWrite(items);
  };
})();
// 2026-12-12 대표 신고 '제목 복사 안 됨': 한 줄(제목·태그)은 execCommand로 먼저 복사하고, 안 되면 clipboard API로
(function(){if(!navigator.clipboard)return;var ow=navigator.clipboard.writeText&&navigator.clipboard.writeText.bind(navigator.clipboard);
function legacy(s){var a=document.createElement('textarea');a.value=s;a.setAttribute('readonly','');a.style.cssText='position:fixed;top:0;left:0;opacity:0';document.body.appendChild(a);a.focus();a.select();var ok=false;try{ok=document.execCommand('copy')}catch(e){}a.remove();return ok}
navigator.clipboard.writeText=function(s){s=String(s);if(!/\n/.test(s)&&legacy(s))return Promise.resolve();return ow?ow(s):Promise.reject(new Error('copy failed'))};})();

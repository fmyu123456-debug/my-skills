// Pure helpers shared with Code.gs (kept in sync by hand; Code.gs has no modules).
export const HEADERS = ['접수시각', '주문번호', '상태', '라인', '레퍼런스', '아이이름', '스토리', '신청자', '휴대폰', '인스타',
  '홍보동의', '사진폴더', '초안링크', '검수 OK', '완성링크', '사용크레딧', '메모',
  '보호자확인', '후기표시동의', '알림톡동의', '생일', '제작도구삭제'];

const LINES = { hero: '히어로', princess: '공주' };

export function safeCell(v) {
  const s = String(v ?? '');
  return /^[=+\-@]/.test(s) ? `'${s}` : s;
}

export function buildRow(body, receivedAt, folderUrl) {
  const c = body.contact || {};
  return [
    receivedAt, safeCell(body.orderId), '접수', LINES[body.line] || safeCell(body.line), safeCell(body.referenceId),
    safeCell(body.childName), safeCell(body.story), safeCell(c.name), safeCell(c.phone), safeCell(c.instagram),
    body.consentPromo ? '예' : '아니오', folderUrl, '', false, '', '', '',
    body.consentGuardian ? '예' : '아니오', body.consentReview ? '예' : '아니오',
    body.consentAlimtalk ? '예' : '아니오', body.consentAlimtalk ? safeCell(body.birthday) : '', false,
  ];
}

export const isDuplicate = (existingOrderIds, orderId) => existingOrderIds.includes(orderId);

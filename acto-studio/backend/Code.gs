/**
 * 액토 스튜디오 체험단 신청 접수 (Google Apps Script 웹 앱)
 * 시트 '주문'에 한 줄을 쓰고, 사진은 드라이브 'Acto Studio 주문/{주문번호}/'에 저장한다.
 * 설치 방법은 SETUP.md.
 */
var SHEET_NAME = '주문';
var ROOT_FOLDER = 'Acto Studio 주문';
var HEADERS = ['접수시각', '주문번호', '상태', '라인', '레퍼런스', '아이이름', '스토리', '신청자', '휴대폰', '인스타',
  '홍보동의', '사진폴더', '초안링크', '검수 OK', '완성링크', '사용크레딧', '메모',
  '보호자확인', '후기표시동의', '알림톡동의', '생일', '제작도구삭제'];
var LINES = { hero: '히어로', princess: '공주' };
var ID_PATTERN = /^AK-\d{6}-[A-Z0-9]{4}$/;

function safeCell(v) {
  var s = String(v == null ? '' : v);
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}

function buildRow(body, receivedAt, folderUrl) {
  var c = body.contact || {};
  return [
    receivedAt, safeCell(body.orderId), '접수', LINES[body.line] || safeCell(body.line), safeCell(body.referenceId),
    safeCell(body.childName), safeCell(body.story), safeCell(c.name), safeCell(c.phone), safeCell(c.instagram),
    body.consentPromo ? '예' : '아니오', folderUrl, '', false, '', '', '',
    body.consentGuardian ? '예' : '아니오', body.consentReview ? '예' : '아니오',
    body.consentAlimtalk ? '예' : '아니오', body.consentAlimtalk ? safeCell(body.birthday) : '', false
  ];
}

function json(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

function sheet() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sh = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
  if (sh.getLastRow() === 0) {
    sh.appendRow(HEADERS);
    sh.setFrozenRows(1);
  }
  return sh;
}

function folderFor(orderId) {
  var roots = DriveApp.getFoldersByName(ROOT_FOLDER);
  var root = roots.hasNext() ? roots.next() : DriveApp.createFolder(ROOT_FOLDER);
  var subs = root.getFoldersByName(orderId);
  return subs.hasNext() ? subs.next() : root.createFolder(orderId);
}

function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var body = JSON.parse(e.postData.contents);
    if (!ID_PATTERN.test(body.orderId || '')) return json({ ok: false, error: 'orderId' });
    if (body.consentRequired !== true || body.consentGuardian !== true || body.consentReview !== true) {
      return json({ ok: false, error: 'consent' });
    }
    var photos = body.photos || [];
    if (photos.length < 3 || photos.length > 5) return json({ ok: false, error: 'photos' });

    var sh = sheet();
    var last = sh.getLastRow();
    var ids = last > 1 ? sh.getRange(2, 2, last - 1, 1).getValues().map(function (r) { return String(r[0]); }) : [];
    if (ids.indexOf(body.orderId) !== -1) return json({ ok: true, orderId: body.orderId, duplicate: true });

    var folder = folderFor(body.orderId);
    photos.forEach(function (p, i) {
      var m = /^data:(image\/jpeg);base64,(.+)$/.exec(p.dataUrl || '');
      if (!m) return;
      folder.createFile(Utilities.newBlob(Utilities.base64Decode(m[2]), m[1], 'photo-' + (i + 1) + '.jpg'));
    });

    sh.appendRow(buildRow(body, new Date(), folder.getUrl()));
    sh.getRange(sh.getLastRow(), 14).insertCheckboxes();
    sh.getRange(sh.getLastRow(), 22).insertCheckboxes();
    return json({ ok: true, orderId: body.orderId });
  } catch (err) {
    return json({ ok: false, error: 'server' });
  } finally {
    lock.releaseLock();
  }
}

function doGet() {
  return json({ ok: true, service: 'acto-orders' });
}

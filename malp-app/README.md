# 말피 앱 (안드로이드)
MALP 말피 앱 아티팩트의 첫 화면을 폰 앱으로 옮긴 것. 도구를 누르면 로그인되어 있는 크롬으로 열린다. 권한은 쓰지 않는다.
- 도구 목록과 화면: `assets/index.html` (주소는 배열 `A`), 아이콘 길게 누르기 목록: `res/xml/shortcuts.xml`
- 만들기: `ANDROID_HOME=... OUT=... REVIEWS=구글시트주소 ./build.sh` (platforms;android-35, build-tools;35.0.0 필요)
- 서명 열쇠는 저장소에 넣지 않는다. 열쇠가 바뀌면 폰에서 앱을 지우고 다시 깔아야 한다(앱에 저장되는 자료는 없음).
- 그림: 8번 시안(큰 얼굴). 도구마다 직업 부캐 얼굴(`assets/<도구>.webp`), 앱 아이콘 `res/drawable-nodpi/face.webp`
- 체험단 확인표 주소는 공개 저장소에 적지 않는다. 만들 때 REVIEWS로 넣는다.

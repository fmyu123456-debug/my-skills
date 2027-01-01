# 말피 앱 (안드로이드)
MALP 말피 앱 아티팩트의 첫 화면을 폰 앱으로 옮긴 것. 도구를 누르면 로그인되어 있는 크롬으로 열린다. 권한은 인터넷 하나만 쓴다.
- 도구 목록과 화면: `assets/index.html` (주소는 배열 `A`), 아이콘 길게 누르기 목록: `res/xml/shortcuts.xml`
- 만들기: `ANDROID_HOME=... OUT=... ./build.sh` (platforms;android-35, build-tools;35.0.0 필요)
- 서명 열쇠는 저장소에 넣지 않는다. 열쇠가 바뀌면 폰에서 앱을 지우고 다시 깔아야 한다(앱에 저장되는 자료는 없음).
- 그림: 8번 시안(큰 얼굴). 도구마다 직업 부캐 얼굴(`assets/<도구>.webp`), 앱 아이콘 `res/drawable-nodpi/face.webp`
- **자동 업데이트(3.0부터, 2027-01-01 대표 지시)**: 앱은 열 때마다 이 저장소의 `assets/live.json`을 보고 번호가 크면 `assets/`를 받아 화면을 바꾼다. main과 claude/great-mendel-aujz6k 중 번호가 큰 쪽을 쓴다.
  - 도구 추가, 글자, 그림 바꾸기: `assets/`를 고치고 `python3 live.py` → 커밋, 푸시. 앱 파일을 새로 만들거나 대표님이 다시 깔 필요가 없다. 3.1부터는 바로, 3.0은 5분쯤 뒤부터 받는다(깃허브 브랜치 주소가 5분까지 예전 파일을 준다).
  - 앱 파일을 새로 만들어야 하는 것: 아이콘, 앱 이름, 길게 누르기 목록, 자바 코드. 이때만 versionCode와 MainActivity의 APP을 같이 올린다.
  - 새로 고침 단추(앱 3.1부터, versionCode 5): 화면이 `https://malp.invalid/refresh`로 가면 앱이 바로 확인한다. 앱이 `<html data-app=번호>`를 넣어 줄 때만 단추가 보인다.
  - 저장소가 공개라서 `assets/`에는 손님 정보나 비밀번호를 넣지 않는다. 두 브랜치가 모두 없어지거나 저장소가 비공개가 되면 업데이트가 멈추고 마지막 화면이 그대로 나온다.

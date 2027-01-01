#!/bin/bash
# 말피 앱 만들기: ANDROID_HOME, KEYSTORE(없으면 새로 만듦), OUT(결과 폴더), REVIEWS(체험단 확인표 주소, 저장소에는 넣지 않음)
set -euo pipefail
cd "$(dirname "$0")"
: "${ANDROID_HOME:?}" "${OUT:?}" "${REVIEWS:?}"
KEYSTORE=${KEYSTORE:-$OUT/malp.jks}
BT=$ANDROID_HOME/build-tools/35.0.0; JAR=$ANDROID_HOME/platforms/android-35/android.jar
W=$OUT/work; rm -rf "$W"; mkdir -p "$W/c"
cp -r assets "$W/assets"; python3 - "$W/assets/index.html" "$REVIEWS" <<'E'
import sys
p,u=sys.argv[1:];s=open(p).read();assert s.count("@REVIEWS@")==1;open(p,"w").write(s.replace("@REVIEWS@",u))
E
"$BT/aapt2" compile --dir res -o "$W/res.zip"
"$BT/aapt2" link -I "$JAR" --manifest AndroidManifest.xml -A "$W/assets" -o "$W/u.apk" "$W/res.zip"
javac --release 11 -cp "$JAR" -d "$W/c" $(find src -name '*.java')
"$BT/d8" --release --min-api 30 --lib "$JAR" --output "$W" $(find "$W/c" -name '*.class')
(cd "$W" && zip -q u.apk classes.dex)
"$BT/zipalign" -f -p 4 "$W/u.apk" "$W/a.apk"
[ -f "$KEYSTORE" ] || keytool -genkeypair -keystore "$KEYSTORE" -storepass malpapp -alias malp -keyalg RSA -keysize 3072 -validity 10000 -dname "CN=MALP"
"$BT/apksigner" sign --ks "$KEYSTORE" --ks-pass pass:malpapp --v2-signing-enabled true --out "$OUT/malp.apk" "$W/a.apk"
"$BT/apksigner" verify --verbose "$OUT/malp.apk" | head -4
ls -l "$OUT/malp.apk"

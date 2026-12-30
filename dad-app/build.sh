#!/bin/bash
# 아빠 앱 만들기: ANDROID_HOME, SON(전화할 번호), KEYSTORE(없으면 새로 만듦), OUT(결과 폴더)
set -euo pipefail
cd "$(dirname "$0")"
: "${ANDROID_HOME:?}" "${OUT:?}" "${SON:?}"
KEYSTORE=${KEYSTORE:-$OUT/dad.jks}
BT=$ANDROID_HOME/build-tools/35.0.0; JAR=$ANDROID_HOME/platforms/android-35/android.jar
W=$OUT/work; rm -rf "$W"; mkdir -p "$W/c"; cp -r assets "$W/a"
python3 - "$W/a/index.html" mats.js "$SON" <<'E'
import sys
f,m,s=sys.argv[1:];t=open(f).read().replace("__MATS__",open(m).read()).replace("__SON__",s);open(f,"w").write(t)
E
"$BT/aapt2" compile --dir res -o "$W/res.zip"
"$BT/aapt2" link -I "$JAR" --manifest AndroidManifest.xml -A "$W/a" -o "$W/u.apk" "$W/res.zip"
javac --release 11 -cp "$JAR" -d "$W/c" $(find src -name '*.java')
"$BT/d8" --release --min-api 30 --lib "$JAR" --output "$W" $(find "$W/c" -name '*.class')
(cd "$W" && zip -q u.apk classes.dex)
"$BT/zipalign" -f -p 4 "$W/u.apk" "$W/a.apk"
[ -f "$KEYSTORE" ] || keytool -genkeypair -keystore "$KEYSTORE" -storepass malpapp -alias malp -keyalg RSA -keysize 3072 -validity 10000 -dname "CN=MALP"
"$BT/apksigner" sign --ks "$KEYSTORE" --ks-pass pass:malpapp --v2-signing-enabled true --out "$OUT/dad.apk" "$W/a.apk"
"$BT/apksigner" verify --verbose "$OUT/dad.apk" | head -4
ls -l "$OUT/dad.apk"

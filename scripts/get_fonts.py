"""무료 한글 폰트(구글 폰트, OFL 상업용 가능)를 굵기별 TTF로 한 번에 받는다.
사용: python3 scripts/get_fonts.py [저장폴더]   (기본 ./fonts)
"""
import os, re, sys, urllib.request, urllib.error
FAMILIES = ["Black Han Sans","Jua","Do Hyeon","Noto Sans KR","Noto Serif KR","Nanum Gothic","Nanum Myeongjo",
 "Nanum Pen Script","Nanum Brush Script","Nanum Gothic Coding","Gothic A1","Gowun Dodum","Gowun Batang","Sunflower",
 "Gaegu","Hi Melody","Gamja Flower","Poor Story","Single Day","Yeon Sung","Song Myung","Stylish","Cute Font",
 "East Sea Dokdo","Dokdo","Kirang Haerang","Gugi","Black And White Picture","Hahmlet","IBM Plex Sans KR","Orbit",
 "Dongle","Gasoek One","Diphylleia","Grandiflora One","Bagel Fat One","Moirai One","Gowun Batang","Nanum Gothic"]
OUT = sys.argv[1] if len(sys.argv) > 1 else "fonts"
os.makedirs(OUT, exist_ok=True)
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "curl/8"}), timeout=60) as r:
        return r.read()
ok = 0
for fam in dict.fromkeys(FAMILIES):
    name = fam.replace(" ", "")
    for w in [100, 200, 300, 400, 500, 600, 700, 800, 900]:
        path = os.path.join(OUT, f"{name}-{w}.ttf")
        if os.path.exists(path): ok += 1; continue
        try:
            css = get(f"https://fonts.googleapis.com/css2?family={fam.replace(' ', '+')}:wght@{w}").decode()
        except urllib.error.HTTPError:
            continue  # 그 굵기 없음
        m = re.search(r"url\((https://[^)]+\.ttf)\)", css)
        if not m: continue
        open(path, "wb").write(get(m.group(1))); ok += 1
        print(fam, w, flush=True)
# npm 무료 폰트 (프리텐다드·수트·원티드산스·갈무리)
import subprocess, tarfile, glob, shutil, tempfile
NPM = {"pretendard": "dist/public/static/alternative/Pretendard-*.ttf", "@sun-typeface/suit": "fonts/static/ttf/SUIT-*.ttf",
       "wanted-sans": "fonts/ttf/*.ttf", "galmuri": "dist/Galmuri*.ttf"}
tmp = tempfile.mkdtemp()
for pkg, pat in NPM.items():
    try:
        tgz = subprocess.run(["npm", "pack", pkg, "--silent"], cwd=tmp, capture_output=True, text=True).stdout.strip().split("\n")[-1]
        tarfile.open(os.path.join(tmp, tgz)).extractall(os.path.join(tmp, pkg.replace("/", "_")))
        for f in glob.glob(os.path.join(tmp, pkg.replace("/", "_"), "package", pat)):
            if "Bitmap" in f or "Mono" in f: continue
            shutil.copy(f, OUT); ok += 1
    except Exception as e:
        print("npm 실패", pkg, e)
print("받은 파일", ok)

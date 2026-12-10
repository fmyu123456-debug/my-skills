"""클립을 이어 붙여 1080x1920 30fps 바탕 영상(base.mp4)을 만들고, 실제 컷 시점을 출력한다.
사용: python3 base.py config.json
config의 shots: [클립이름, 클립 안 시작초, 타임라인 시작초, 속도(1=원속, 0.74=느리게)]
첫 컷은 9% 천천히 확대. 출력된 cuts를 config의 cuts에 그대로 넣고 render.py 실행."""
import subprocess,os,json,sys
cfg=json.load(open(sys.argv[1])); C=cfg['clips_dir']; E=cfg['edit_dir']; S=f'{E}/seg'; os.makedirs(S,exist_ok=True)
SH=cfg['shots']; END=cfg['end']; L=[]; cut=0; CUTS=[]
for k,(c,i,t,sp) in enumerate(SH):
    d=(SH[k+1][2] if k+1<len(SH) else END)-t
    vf=f'setpts=PTS/{sp},scale=1080:1938,crop=1080:1920,fps=30'
    if k==0: vf=f"scale=w='trunc(1080*(1+0.09*t/{d:.3f})/2)*2':h=-2:eval=frame,crop=1080:1920,fps=30"
    o=f'{S}/{k:02d}.mp4'; L.append(o)
    subprocess.run(f'ffmpeg -y -v error -ss {i} -i {C}/{c}.mp4 -vf "{vf}" -t {d:.4f} -an -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p {o}',shell=True,check=True)
    n=int(subprocess.run(f'ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 {o}',shell=True,capture_output=True,text=True).stdout)
    cut+=n/30; CUTS.append(round(cut,3))
open(f'{S}/list.txt','w').write(''.join(f"file '{x}'\n" for x in L))
subprocess.run(f'ffmpeg -y -v error -f concat -safe 0 -i {S}/list.txt -c copy {E}/base.mp4',shell=True,check=True)
print('cuts (마지막 값이 실제 END):',json.dumps(CUTS))

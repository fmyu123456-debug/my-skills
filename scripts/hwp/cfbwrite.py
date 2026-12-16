import struct, math
END=0xFFFFFFFE; FREE=0xFFFFFFFF; FATSECT=0xFFFFFFFD; NOSTREAM=0xFFFFFFFF
def write_cfb(path, streams):
    """streams: dict 'a/b' -> bytes"""
    # build tree
    nodes=[{'name':'Root Entry','type':5,'kids':{},'data':b''}]
    def get_storage(parts):
        cur=nodes[0]
        for p in parts:
            if p not in cur['kids']:
                n={'name':p,'type':1,'kids':{},'data':b''}; nodes.append(n); cur['kids'][p]=n
            cur=cur['kids'][p]
        return cur
    for k,v in streams.items():
        parts=k.split('/'); st=get_storage(parts[:-1])
        n={'name':parts[-1],'type':2,'kids':{},'data':v}; nodes.append(n); st['kids'][parts[-1]]=n
    for i,n in enumerate(nodes): n['id']=i; n['l']=n['r']=n['c']=NOSTREAM
    def key(n): return (len(n['name']), n['name'].upper())
    def build(lst):
        if not lst: return NOSTREAM
        m=len(lst)//2; n=lst[m]; n['l']=build(lst[:m]); n['r']=build(lst[m+1:]); return n['id']
    for n in nodes:
        if n['type'] in (1,5): n['c']=build(sorted(n['kids'].values(),key=key))
    # mini stream
    mini=bytearray(); minifat=[]
    big=[]
    for n in nodes:
        if n['type']!=2: continue
        d=n['data']
        if len(d)<4096:
            if not d: n['start']=END; continue
            cnt=math.ceil(len(d)/64); s=len(mini)//64; n['start']=s
            minifat += [s+i+1 for i in range(cnt-1)]+[END]
            mini+=d+b'\0'*(cnt*64-len(d))
        else: big.append(n)
    ndir=math.ceil(len(nodes)*128/512)
    nmf=math.ceil(len(minifat)*4/512) if minifat else 0
    nms=math.ceil(len(mini)/512)
    nbig=sum(math.ceil(len(n['data'])/512) for n in big)
    other=ndir+nmf+nms+nbig
    nfat=1
    while nfat*128 < other+nfat: nfat+=1
    assert nfat<=109
    fat=[FREE]*(nfat*128); sec=0; out=[]
    def chain(cnt):
        nonlocal sec
        s=sec
        for i in range(cnt): fat[sec+i]= (sec+i+1) if i<cnt-1 else END
        sec+=cnt; return s if cnt else END
    for i in range(nfat): fat[i]=FATSECT
    sec=nfat
    dirstart=chain(ndir); mfstart=chain(nmf); msstart=chain(nms)
    for n in big: n['start']=chain(math.ceil(len(n['data'])/512))
    nodes[0]['start']=msstart if nms else END; nodes[0]['size']=len(mini)
    # directory
    dirb=bytearray()
    for n in nodes:
        nm=n['name'].encode('utf-16le')+b'\0\0'
        e=nm.ljust(64,b'\0')+struct.pack('<HBBIII',len(nm),n['type'],1,n['l'],n['r'],n['c'])
        e+=b'\0'*16+b'\0'*4+b'\0'*16
        size=n.get('size', len(n['data']))
        start=n.get('start', END if n['type']!=5 else END)
        if n['type']==1: start=0; size=0
        e+=struct.pack('<IQ',start,size)
        assert len(e)==128; dirb+=e
    while len(dirb)%512: dirb+=(b'\0'*64+struct.pack('<HBBIII',0,0,0,NOSTREAM,NOSTREAM,NOSTREAM)+b'\0'*48)
    mfb=b''.join(struct.pack('<I',x) for x in minifat); mfb+=b'\xff'*((-len(mfb))%512)
    msb=bytes(mini)+b'\0'*((-len(mini))%512)
    bigb=b''.join(n['data']+b'\0'*((-len(n['data']))%512) for n in big)
    fatb=b''.join(struct.pack('<I',x) for x in fat)
    difat=[i for i in range(nfat)]+[FREE]*(109-nfat)
    hdr=bytes.fromhex('D0CF11E0A1B11AE1')+b'\0'*16+struct.pack('<HHHHH',0x3E,3,0xFFFE,9,6)+b'\0'*6
    hdr+=struct.pack('<IIIIIIIII',0,nfat,dirstart,0,4096,mfstart if nmf else END,nmf,END,0)
    hdr+=b''.join(struct.pack('<I',x) for x in difat)
    assert len(hdr)==512
    open(path,'wb').write(hdr+fatb+dirb+mfb+msb+bigb)

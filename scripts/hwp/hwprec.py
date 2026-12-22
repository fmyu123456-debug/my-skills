import olefile,zlib,struct,sys
def read(path):
    o=olefile.OleFileIO(path)
    d=zlib.decompress(o.openstream('BodyText/Section0').read(),-15)
    recs=[];i=0
    while i<len(d):
        h=struct.unpack('<I',d[i:i+4])[0]; tag=h&0x3ff; lvl=(h>>10)&0x3ff; sz=h>>20; i+=4
        if sz==0xfff: sz=struct.unpack('<I',d[i:i+4])[0]; i+=4
        recs.append([tag,lvl,d[i:i+sz]]); i+=sz
    return o,recs
if __name__=='__main__':
    o,recs=read(sys.argv[1])
    for n,(t,l,b) in enumerate(recs):
        extra=''
        if t==72 and len(b)>=16:
            pc,prop=struct.unpack('<hI',b[:6]); col,row,cs,rs=struct.unpack('<HHHH',b[8:16]); extra=f'paras={pc} col={col} row={row} span={cs}x{rs}'
        if t==66: extra='nchars=%d'%(struct.unpack('<I',b[:4])[0]&0x7fffffff)+' len=%d'%len(b)
        if t==67: extra=repr(b.decode('utf-16le','replace')[:30])
        print(n,t,l,len(b),extra)

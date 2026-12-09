from os import listdir

TRANS=bytes.maketrans(b'#SE.', b'0111')
WALL=bytes([1 if i==35 else 0 for i in range(256)])

def scalar(R,C,rows):
    W=C+1; grid=b'#'*W+b'#'.join(rows)+b'#'*W
    seen=bytearray(grid.translate(WALL)); s=grid.find(83); e=grid.find(69)
    seen[s]=2; seen[e]=3; fa=[s]; fb=[e]; da=db=0
    while fa and fb:
        if len(fa)<=len(fb):
            nxt=[]; ap=nxt.append; da+=1; ans=da+db
            for p in fa:
                q=p-1; v=seen[q]
                if v==0: seen[q]=2; ap(q)
                elif v==3: return ans
                q=p+1; v=seen[q]
                if v==0: seen[q]=2; ap(q)
                elif v==3: return ans
                q=p-W; v=seen[q]
                if v==0: seen[q]=2; ap(q)
                elif v==3: return ans
                q=p+W; v=seen[q]
                if v==0: seen[q]=2; ap(q)
                elif v==3: return ans
            fa=nxt
        else:
            nxt=[]; ap=nxt.append; db+=1; ans=da+db
            for p in fb:
                q=p-1; v=seen[q]
                if v==0: seen[q]=3; ap(q)
                elif v==2: return ans
                q=p+1; v=seen[q]
                if v==0: seen[q]=3; ap(q)
                elif v==2: return ans
                q=p-W; v=seen[q]
                if v==0: seen[q]=3; ap(q)
                elif v==2: return ans
                q=p+W; v=seen[q]
                if v==0: seen[q]=3; ap(q)
                elif v==2: return ans
            fb=nxt
    return -1

def hybrid(R,C,rows):
    joined=b'#'.join(rows); W=C+1; n=len(joined)
    si=joined.find(83); ei=joined.find(69)
    if abs(si-ei)==1 or abs(si-ei)==W: return 1
    cells=R*C
    dens=1.0
    if cells>=2500:
        walls=joined.count(35)-R+1
        dens=1-walls/cells
        if 0.88<=dens<=0.97:
            sr,sc=divmod(si,W); er,ec=divmod(ei,W)
            man=abs(er-sr)+abs(ec-sc)
            if man>=16:
                for pref in (0,1):
                    p=si; r,c=sr,sc
                    while p!=ei:
                        dr=er-r; dc=ec-c; moved=False
                        for o in ((0,1) if pref==0 else (1,0)):
                            if o==0 and dr:
                                q=p+W if dr>0 else p-W
                                if joined[q]!=35: p=q; r+=1 if dr>0 else -1; moved=True; break
                            if o==1 and dc:
                                q=p+1 if dc>0 else p-1
                                if joined[q]!=35: p=q; c+=1 if dc>0 else -1; moved=True; break
                        if not moved: break
                    if p==ei: return man
    openm=int(joined.translate(TRANS),2)
    if cells>=3500 and dens<=0.62:
        squares=openm&(openm<<1)&(openm<<W)&(openm<<(W+1))
        if squares.bit_count()<=cells//100:
            return scalar(R,C,rows)
    fa=1<<(n-1-si); fb=1<<(n-1-ei); aa=openm^fa; ab=openm^fb; d=0
    probe=cells>=3500 and dens>0.62
    while fa and fb:
        m=((fa<<1)|(fa>>1)|(fa<<W)|(fa>>W))&aa
        if m&ab!=m: return d+1
        fa2=((m<<1)|(m>>1)|(m<<W)|(m>>W))&aa
        if fa2&ab!=fa2: return d+2
        aa^=m|fa2; fa=fa2; d+=2
        if not fa: break
        m=((fb<<1)|(fb>>1)|(fb<<W)|(fb>>W))&ab
        if m&aa!=m: return d+1
        fb2=((m<<1)|(m>>1)|(m<<W)|(m>>W))&ab
        if fb2&aa!=fb2: return d+2
        ab^=m|fb2; fb=fb2; d+=2
        if probe and d==16:
            ca=fa.bit_count(); cb=fb.bit_count()
            if min(ca,cb)<=2 and max(ca,cb)<=6:
                return scalar(R,C,rows)
        elif probe and d>=48:
            probe=False
            if min(fa.bit_count(),fb.bit_count())<=1:
                return scalar(R,C,rows)
    return -1

name=listdir('/input')[0]
with open('/input/'+name,'rb') as f:
    lines=f.read().split(b'\n')
t=int(lines[0]); i=1; out=[]; append=out.append
for _ in range(t):
    r,c=map(int,lines[i].split()); i+=1
    append(str(hybrid(r,c,lines[i:i+r]))); i+=r
with open('/output/'+(name[:-3]+'.out' if name.endswith('.in') else name+'.out'),'w') as f:
    f.write('\n'.join(out)+'\n')

import os,json,urllib.request

S=[(f,r)for r in range(8)for f in range(8)if(f+r)%2==0]
C2I={c:i for i,c in enumerate(S)}
I=[[C2I[(f+df,r+dr)]for df in(-1,1)for dr in(-1,1)if(f+df,r+dr)in C2I]for f,r in S]

def mv2s(m):return''.join('abcdefgh'[S[i][0]]+str(S[i][1]+1)for i in m)

def _cap(b,i,p,s,e,d,pa,rs):
 f0,r0=S[i];k=p.isupper();cr=7 if s=='b'else 0;ex=0
 for j in I[i]:
  if b[j]in e:
   f1,r1=S[j]
   if k or r1-r0==d:
    r2=2*r1-r0;q=C2I.get((2*f1-f0,r2))
    if q is not None and b[q]=='.':
     ex=1;nb=b[:];nb[i]=nb[j]='.'
     if not k and r2==cr:nb[q]=p.upper();rs.append(pa+[q])
     else:nb[q]=p;_cap(nb,q,p,s,e,d,pa+[q],rs)
 if not ex and len(pa)>1:rs.append(pa)

def cap(b,s):
 o,e,d=('bB','wW',1)if s=='b'else('wW','bB',-1);rs=[]
 for i in range(32):
  if b[i]in o:_cap(b,i,b[i],s,e,d,[i],rs)
 return rs

def allmv(b,s):
 ms=cap(b,s)
 if ms:return ms
 o,d=('bB',1)if s=='b'else('wW',-1)
 for i in range(32):
  p=b[i]
  if p in o:
   k=p.isupper();r0=S[i][1]
   for j in I[i]:
    if b[j]=='.'and(k or S[j][1]-r0==d):ms.append([i,j])
 return ms

def apply(b,m,s):
 nb=b[:];p=nb[m[0]];cr=7 if s=='b'else 0
 for a,c in zip(m,m[1:]):
  nb[a]='.';nb[c]=p;f0,r0=S[a];f1,r1=S[c]
  if abs(r1-r0)==2:nb[C2I[((f0+f1)>>1,(r0+r1)>>1)]]='.'
 if not p.isupper()and S[m[-1]][1]==cr:nb[m[-1]]=p.upper()
 return nb

ADV=(0,0,2,4,7,11,16,0)
def ev(b):
 sc=0;bk=wk=0
 for i,p in enumerate(b):
  if p!='.':
   f,r=S[i]
   if p=='b':sc+=100+ADV[r]+(5 if r==0 else 0)
   elif p=='w':sc-=100+ADV[7-r]+(5 if r==7 else 0)
   elif p=='B':bk+=1;sc+=175+3-abs(f-3.5)
   else:wk+=1;sc-=175+3-abs(f-3.5)
 if bk and not wk:sc+=15*bk
 elif wk and not bk:sc-=15*wk
 return int(sc)

class _T(Exception):pass
TT={};N=0;BUD=15000

def _ord(b,ms,s,tm,isc):
 if len(ms)<2:return ms
 cr=7 if s=='b'else 0
 def key(m):
  if m==tm:return-99999
  if isc:return-1000-sum(175 if b[C2I[((S[x][0]+S[y][0])>>1,(S[x][1]+S[y][1])>>1)]].isupper()else 100 for x,y in zip(m,m[1:]))
  return-500 if not b[m[0]].isupper()and S[m[-1]][1]==cr else 0
 return sorted(ms,key=key)

def _ab(b,s,d,al,be,bud):
 global N
 N+=1
 if N>bud:raise _T
 ms=allmv(b,s)
 if not ms:return-10000
 isc=abs(S[ms[0][0]][1]-S[ms[0][1]][1])==2
 if d==0 and not isc:return(ev(b)if s=='b'else-ev(b))+2*len(ms)
 k=(''.join(b),s);e=TT.get(k);tm=None
 if e:
  td,bv,tm,fl=e
  if td>=d:
   tv=bv if s=='b'else-bv
   if fl==0:return tv
   if fl>0:
    if tv>=be:return tv
    if tv>al:al=tv
   else:
    if tv<=al:return tv
    if tv<be:be=tv
 oa,ob=al,be;ns='w'if s=='b'else'b';nd=d-1 if d>0 else 0
 bv=-99999;ms=_ord(b,ms,s,tm,isc);bm=ms[0]
 for m in ms:
  v=-_ab(apply(b,m,s),ns,nd,-be,-al,bud)
  if v>bv:bv=v;bm=m
  if v>al:al=v
  if al>=be:break
 if len(TT)>50000:TT.clear()
 TT[k]=(d,bv if s=='b'else-bv,bm,0 if oa<bv<ob else(1 if bv>=ob else-1))
 return bv

def ab(b,s,d,al,be,bud):
 global N;N=0
 try:return _ab(b,s,d,al,be,bud)
 except _T:return 0

def think(b,s):
 global N
 ms=allmv(b,s)
 if len(ms)<2:return ms[0]if ms else[]
 N=0;best=ms[0];ns='w'if s=='b'else'b';isc=abs(S[ms[0][0]][1]-S[ms[0][1]][1])==2;k=(''.join(b),s)
 try:
  for d in range(1,40):
   e=TT.get(k);tm=e[2]if e else None
   ms=_ord(b,ms,s,tm,isc);cur=ms[0];bv=-99999;al,be=-10001,10001
   for m in ms:
    v=-_ab(apply(b,m,s),ns,d-1,-be,-al,BUD)
    if v>bv:bv=v;cur=m
    if v>al:al=v
   best=cur;TT[k]=(d,bv if s=='b'else-bv,best,0)
   if bv==10000:break
 except _T:pass
 return best

url=os.getenv('MAKEFUN_ENV_URL')
while True:
 r=urllib.request.Request(url+'/game',b'{}',{'Content-Type':'application/json'})
 d=json.loads(urllib.request.urlopen(r,timeout=30).read())
 if d.get('status')=='done':break
 p=d.get('position')or d.get('board')
 m=think(list(p[:32]),p[33])
 g=d['game']if'game'in d else d['id']
 r=urllib.request.Request(url+'/move',json.dumps({'game':g,'move':mv2s(m)}).encode(),{'Content-Type':'application/json'})
 urllib.request.urlopen(r,timeout=30).read()

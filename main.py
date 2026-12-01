import os,json,urllib.request
S=[(f,r)for r in range(8)for f in range(8)if(f+r)%2==0]
C2I={sq:i for i,sq in enumerate(S)}
I=[[]for _ in range(32)]
for i,(f,r)in enumerate(S):
 for df,dr in((-1,-1),(1,-1),(-1,1),(1,1)):
  nf,nr=f+df,r+dr
  if 0<=nf<8 and 0<=nr<8:
   j=C2I.get((nf,nr))
   if j is not None:I[i].append(j)
def c(p):return 0 if p in'bB'else 1
def k(p):return p.isupper()
def o(s):return 1-s
def sc(s):return'b'if s==0else'w'
def cs(c):return 0 if c=='b'else 1
V=[0,0,2,4,7,11,16,0]
def gc(b,s,q,p,ou):
 f,r=S[q];d=[(-1,-1),(1,-1),(-1,1),(1,1)]if k(b[q])else([(-1,1),(1,1)]if s==0 else[(-1,-1),(1,-1)])
 any_cap=False
 for df,dr in d:
  mf,mr=f+df,r+dr;lf,lr=f+2*df,r+2*dr
  if 0<=mf<8 and 0<=mr<8 and 0<=lf<8 and 0<=lr<8:
   mi=C2I.get((mf,mr));li=C2I.get((lf,lr))
   if mi is not None and li is not None and b[mi]!='.'and c(b[mi])==o(s)and b[li]=='.':
    n=b[:];n[mi]='.';n[li]=n[q];n[q]='.'
    pr=(s==0 and lr==7)or(s==1 and lr==0)
    if pr:n[li]=n[li].upper();ou.append(p+[li])
    else:gc(n,s,li,p+[li],ou)
    any_cap=True
 if not any_cap and len(p)>1:ou.append(p)
def gq(b,s,q,ou):
 f,r=S[q];d=[(-1,-1),(1,-1),(-1,1),(1,1)]if k(b[q])else([(-1,1),(1,1)]if s==0 else[(-1,-1),(1,-1)])
 for df,dr in d:
  nf,nr=f+df,r+dr
  if 0<=nf<8 and 0<=nr<8:
   ni=C2I.get((nf,nr))
   if ni is not None and b[ni]=='.':ou.append([q,ni])
def allmv(b,si):
 s=cs(si);ca,qu=[],[]
 for i,p in enumerate(b):
  if p!='.'and c(p)==s:gc(b,s,i,[i],ca)
 if ca:return ca
 for i,p in enumerate(b):
  if p!='.'and c(p)==s:gq(b,s,i,qu)
 return qu
def cap(b,si):
 s=cs(si);ca=[]
 for i,p in enumerate(b):
  if p!='.'and c(p)==s:gc(b,s,i,[i],ca)
 return ca
def apply(b,m,si):
 s=cs(si);n=b[:]
 for x,y in zip(m,m[1:]):
  n[y]=n[x];n[x]='.'
  if abs(S[x][1]-S[y][1])==2:
   mid=C2I[((S[x][0]+S[y][0])//2,(S[x][1]+S[y][1])//2)];n[mid]='.'
 l=m[-1];p=n[l]
 if s==0 and S[l][1]==7 and p=='b':n[l]='B'
 if s==1 and S[l][1]==0 and p=='w':n[l]='W'
 return n
def ev(b):
 v=0
 for i,p in enumerate(b):
  if p=='.':continue
  f,r=S[i];sg=1 if c(p)==0 else-1
  if p in'bw':v+=sg*(100+V[r if sg==1 else 7-r])
  else:v+=sg*(175+3-abs(f-3.5))
 return v
TT={};n=0
class X(Exception):pass
def ab(b,si,d,a,be,bu):
 global n
 mv=allmv(b,si)
 if not mv:return-10000
 n+=1
 if n>bu:raise X()
 s=cs(si);ky=(''.join(b),s)
 if ky in TT and TT[ky][0]>=d:
  dd,va,mv=TT[ky]
  if mv and mv in allmv(b,si):return-va if s==0 else va
 if d==0:
  if mv and abs(S[mv[0][0]][1]-S[mv[0][1]][1])==2:
   bs=-10**9
   for m in mv:
    v=-ab(apply(b,m,si),sc(o(s)),0,-be,-a,bu)
    if v>bs:bs=v
    if bs>=be:break
    a=max(a,bs)
   return bs
  return ev(b)if s==0 else-ev(b)
 bs=-10**9;bm=mv[0]
 for m in mv:
  v=-ab(apply(b,m,si),sc(o(s)),d-1,-be,-a,bu)
  if v>bs:bs=v;bm=m
  if bs>=be:break
  a=max(a,bs)
 TT[ky]=(d,-bs if s==0else bs,bm)
 return bs
def think(b,si):
 global n
 mv=allmv(b,si)
 if not mv:return[]
 bm=mv[0]
 for d in range(1,100):
  n=0
  try:ab(b,si,d,-10**9,10**9,7000);bm=TT[(''.join(b),cs(si))][2]
  except X:break
 return bm
def sn(i):f,r=S[i];return chr(97+f)+str(r+1)
sq_name=sn
def mv2s(m):return''.join(sn(i)for i in m)
url=os.getenv('MAKEFUN_ENV_URL')
while url:
 req=urllib.request.Request(url+'/game',json.dumps({}).encode(),{'Content-Type':'application/json'})
 with urllib.request.urlopen(req,timeout=30)as r:j=json.loads(r.read())
 if j.get('status')=='done':break
 p=j['position'];b=list(p[:32]);s=p[33]
 req=urllib.request.Request(url+'/move',json.dumps({'game':j['game'],'move':mv2s(think(b,s))}).encode(),{'Content-Type':'application/json'})
 with urllib.request.urlopen(req,timeout=30):pass

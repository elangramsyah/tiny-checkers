import json as J,urllib.request as U
RF=[(s>>2,(s&3)*2+((s>>2)&1)) for s in range(32)]
SQD={rf:s for s,rf in enumerate(RF)}
MPST=(-2,9,5,9,0,0,0,-2,1,7,7,3,6,10,10,4,8,14,14,10,15,19,19,13,19,21,21,21,0,0,0,-2)
KP=[3*(min(f,7-f)+min(r,7-r))-6 for r,f in RF]
STEP=[[SQD.get((r+dr,f+df),-1) for dr,df in((1,-1),(1,1),(-1,-1),(-1,1))] for r,f in RF]
JUMP=[[STEP[m][d] if m>=0 else -1 for d,m in enumerate(r)] for r in STEP]
def jumps(sq,cur,K,dirs,oc,them,tk,out,pa,cz):
 for d in dirs:
  mid=STEP[cur][d];L=JUMP[cur][d]
  if L<0 or (oc>>L)&1 or not (them>>mid)&1:continue
  nt=tk|(1<<mid);np=pa+(L,)
  if not K and (cz>>L)&1:out.append((sq|(L<<5)|1024,nt,np));continue
  n0=len(out)
  jumps(sq,L,K,dirs,oc&~(1<<mid),them&~(1<<mid),nt,out,np,cz)
  if len(out)==n0:out.append((sq|(L<<5),nt,np))
def gen(b,w,kg,sd):
 cz=0xF0000000 if sd==0 else 15
 us,them=(b,w) if sd==0 else (w,b)
 occ=us|them;caps=[];quiet=[];m=us
 while m:
  bit=m&-m;m^=bit;sq=bit.bit_length()-1;K=kg&bit
  dirs=(0,1,2,3) if K else (0,1) if sd==0 else (2,3)
  n0=len(caps)
  jumps(sq,sq,K,dirs,occ&~bit,them,0,caps,(sq,),cz)
  if len(caps)==n0:
   for d in dirs:
    t=STEP[sq][d]
    if t>=0 and not (occ>>t)&1:quiet.append((sq|(t<<5)|1024*(not K and (cz>>t)&1),0,(sq,t)))
 return caps if caps else quiet
def apply(b,w,k,sd,m):
 p,t=m[0],m[1];f=1<<(p&31);tb=1<<((p>>5)&31)
 nk=(k&~t&~f)|tb if k&f or p>>10&1 else k&~t
 if sd==0:return (b&~f)|tb,w&~t,nk
 return b&~t,(w&~f)|tb,nk
def ev(b,w,k,sd):
 s=0;mt=0
 for m,sg in((b,1),(w,-1)):
  while m:
   bit=m&-m;m^=bit;sq=bit.bit_length()-1;i=31-sq if sg<0 else sq
   if k&bit:s+=sg*(300+KP[i]);mt+=sg*300
   else:s+=sg*(100+MPST[i]);mt+=sg*100
 t=abs(mt)*(24-b.bit_count()-w.bit_count())//96
 s+=t if mt>=0 else -t
 return s if sd==0 else -s
MATE=100000
TK=[0]*524288;TV=TK[:]
TN=0;MN=0;KL=[0]*256
def neg(b,w,k,sd,q,d,al,be,py):
 global nd,ab
 nd+=1
 if ab or nd&1023==0 and nd>bg:ab=True;return 0
 if q>=40:return 0
 ms=gen(b,w,k,sd)
 if not ms:return -MATE+py
 if d<=0 and not ms[0][1]:return ev(b,w,k,sd)
 key=b|w<<32|k<<64|sd<<96|q<<97;slot=key&524287;ttm=-1
 if TK[slot]==key:
  v=TV[slot];es=(v&524287)-200000;ef=(v>>19)&3;ttm=(v>>28)&2047
  if (v>>21)&127>=d and (ef==0 or (es>=be if ef==1 else es<=al)):return es
 ms.sort(key=lambda m:(m[0]!=ttm,not m[1],-m[1].bit_count()*8-(m[1]&k).bit_count()*16,m[0]<1024,m[0]!=KL[py&255]))
 a0=al;best=-MATE-1;bmv=0
 for idx,mv in enumerate(ms):
  nb,nw,nk=apply(b,w,k,sd,mv)
  nq=0 if mv[1] else q+1
  qu=not mv[1] and mv[0]<1024
  red=idx>=3 and d>=3 and qu
  if idx==0:s=-neg(nb,nw,nk,sd^1,nq,d-1,-be,-al,py+1)
  else:
   s=-neg(nb,nw,nk,sd^1,nq,d-1-red,-al-1,-al,py+1)
   if red and s>al:s=-neg(nb,nw,nk,sd^1,nq,d-1,-al-1,-al,py+1)
   if al<s<be:s=-neg(nb,nw,nk,sd^1,nq,d-1,-be,-al,py+1)
  if ab:return 0
  if s>best:best=s;bmv=mv
  if s>al:al=s
  if al>=be:
   if qu:KL[py&255]=mv[0]
   break
 TK[slot]=key
 TV[slot]=(best+200000)|((best<=a0)*2+(best>=be))<<19|max(d,0)<<21|bmv[0]<<28
 return best
def choose(b,w,k,sd,q):
 global nd,bg,ab,TN,MN
 ms=gen(b,w,k,sd)
 bg=min(60000,max(2500,(12500000-TN)//max(1,1500-MN)))
 nd=0;ab=False;best=ms[0];ordr=ms
 for d in range(65):
  al=-MATE-1;scored=[]
  for i,mv in enumerate(ordr):
   nb,nw,nk=apply(b,w,k,sd,mv)
   nq=0 if mv[1] else q+1
   if i==0:s=-neg(nb,nw,nk,sd^1,nq,d-1,-MATE-1,MATE+1,1)
   else:
    s=-neg(nb,nw,nk,sd^1,nq,d-1,-al-1,-al,1)
    if s>al:s=-neg(nb,nw,nk,sd^1,nq,d-1,-MATE-1,-al,1)
   if ab:break
   scored.append((s,mv))
   if s>al:al=s
  if ab:break
  ordr=[m for _,m in sorted(scored,key=lambda t:-t[0])];best=ordr[0]
  if nd>bg:break
 TN+=nd;MN+=1
 return "".join("abcdefgh"[(s&3)*2+(s>>2&1)]+str(s//4+1) for s in best[2])
ENV=U.os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 return J.load(U.urlopen(U.Request(ENV+p,data=J.dumps(b).encode())))
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"];b=w=k=0
  for i,ch in enumerate(p[:32]):
   if ch!=".":
    if ch in"bB":b|=1<<i
    else:w|=1<<i
    if ch<"a":k|=1<<i
  g=post("/move",{"game":g["game"],"move":choose(b,w,k,p[33]!="b",int(p[35:]))})

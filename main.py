import json,os
from urllib.request import*
NB=[];NM=[]
for i in range(32):
 r,k=divmod(i,4);c=2*k+(r&1);NM.append("abcdefgh"[c]+chr(r+49))
 NB.append(tuple((r+dr)*4+(c+dc-((r+dr)&1))//2 if 0<=r+dr<8 and 0<=c+dc<8 else-1 for dr,dc in((1,-1),(1,1),(-1,-1),(-1,1))))
Z=[int(x,20)for x in"00001221344357757aa7addafjjf00000110144137735aa55aa5377314410110"]
PM=Z[:32];PK=Z[32:]
INF=10**9
def C(B,i,kg,sd,p,w,out):
 o=2*sd;f=2-o;occ=B[0]|B[1]|B[2]|B[3];grew=0
 for d in DR[kg*2+sd]:
  m=NB[i][d]
  if m<0:continue
  mb=1<<m
  if not mb&(B[f]|B[f+1]):continue
  l=NB[m][d]
  if l<0 or occ>>l&1:continue
  grew=1;lb=1<<l;ib=1<<i;v=300 if mb&B[f+1]else 100
  N=B[:];N[f]&=~mb;N[f+1]&=~mb;N[o+kg]^=ib;N[o+kg]|=lb
  if not kg and(l>=28 if sd==0 else l<4):
   N[o]&=~lb;N[o+1]|=lb;out.append((*N,w+v,p+(l,)))
  else:C(N,l,kg,sd,p+(l,),w+v,out)
 if not grew and w:out.append((*B,w,p))
DR=[(0,1),(2,3)]+[(0,1,2,3)]*2
def G(bm,bk,wm,wk,sd):
 B=[bm,bk,wm,wk];o=2*sd;caps=[];out=[];occ=bm|bk|wm|wk
 for kg in(0,1):
  m=B[o+kg]
  while m:
   b=m&-m;m^=b;i=b.bit_length()-1
   C(B,i,kg,sd,(i,),0,caps)
   for d in DR[kg*2+sd]:
    l=NB[i][d]
    if l<0 or occ>>l&1:continue
    lb=1<<l;ib=1<<i;cr=0 if kg else(l>=28 if sd==0 else l<4)
    N=B[:];N[o+kg]^=ib
    if cr:N[o+1]|=lb
    else:N[o+kg]|=lb
    out.append((*N,0,(i,l)))
 return caps if caps else out
RM=PM[::-1];RK=PK[::-1]
def E(bm,bk,wm,wk,sd):
 def sm(B,T,V):
  s=0
  while B:
   b=B&-B;B^=b;s+=V+T[b.bit_length()-1]
  return s
 d=100*(bm.bit_count()-wm.bit_count())+300*(bk.bit_count()-wk.bit_count())
 raw=sm(bm,PM,100)+sm(bk,PK,300)-sm(wm,RM,100)-sm(wk,RK,300)+d*(24-(bm|bk|wm|wk).bit_count())//64
 return raw if sd==0 else-raw
class Abort(Exception):pass
tt=[None]*(1<<18);kl={};nd=0;bg=0
def S(bm,bk,wm,wk,sd,nc,dep,a,b,p):
 global nd;nd+=1
 if nd>bg:raise Abort
 if nc>=40:return 0
 if dep<=0:
  mv=G(bm,bk,wm,wk,sd)
  if not mv:return-100000+p
  if not mv[0][4]:return E(bm,bk,wm,wk,sd)
  mv.sort(key=lambda m:-m[4]);best=-INF
  for w,x,y,z,cp,pth in mv:
   s=-S(w,x,y,z,sd^1,0,0,-b,-a,p+1)
   if s>best:
    best=s
    if s>a:
     a=s
     if a>=b:break
  return best
 key=(bm,bk,wm,wk,sd,nc);h=hash(key)&262143;ent=tt[h];tm=None
 if ent and ent[0]==key:
  tm=ent[4]
  if ent[1]>=dep:
   if ent[2]==0:return ent[3]
   if ent[2]==1:a=max(a,ent[3])
   elif ent[2]==2:b=min(b,ent[3])
   if a>=b:return ent[3]
 mv=G(bm,bk,wm,wk,sd)
 if not mv:return-100000+p
 kil=kl.get(p)
 mv.sort(key=lambda m:-((1<<30)if m[5]==tm else((1<<20)+m[4]*4)if m[4]else(1<<14)if m[5]==kil else 0))
 a0=a;best=-INF;bm5=None
 for ix,(w,x,y,z,cp,pth)in enumerate(mv):
  nn=0 if cp else nc+1
  if ix==0:s=-S(w,x,y,z,sd^1,nn,dep-1,-b,-a,p+1)
  else:
   s=-S(w,x,y,z,sd^1,nn,dep-1,-a-1,-a,p+1)
   if s>a and s<b:s=-S(w,x,y,z,sd^1,nn,dep-1,-b,-a,p+1)
  if s>best:
   best=s;bm5=pth
   if s>a:
    a=s
    if a>=b:
     if not cp:kl[p]=pth
     break
 fl=2 if best<=a0 else 1 if best>=b else 0
 tt[h]=(key,dep,fl,best,bm5)
 return best
def P(pos):
 f=pos.split();B=[0]*4
 for i,ch in enumerate(f[0]):
  if ch!=".":B["bBwW".index(ch)]|=1<<i
 return(*B,0 if f[1]=="b"else 1,int(f[2]))
def T(p):return"".join(NM[i]for i in p)
def main():
 global nd,bg
 url=os.getenv("MAKEFUN_ENV_URL");sp=0
 def post(p,b):
  return json.load(urlopen(Request(url+p,data=json.dumps(b).encode())))
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   bm,bk,wm,wk,sd,nc=P(g["position"]);mv=G(bm,bk,wm,wk,sd)
   cand=[m for m in mv if T(m[5])in g["legal_moves"]]
   if not cand:pick=g["legal_moves"][0]
   elif len(cand)==1:pick=T(cand[0][5])
   else:
    bg=max(2500,min(100000,(22000000-sp)//((g["games"]-g["game"])*40+25)));nd=0
    best=cand[0]
    try:
     for dep in range(1,64):
      a=-INF;cur=cand[0]
      for m in cand:
       s=-S(m[0],m[1],m[2],m[3],sd^1,0 if m[4]else nc+1,dep-1,-INF,-a,1)
       if s>a:a,cur=s,m
      best=cur;cand.remove(cur);cand.insert(0,cur)
      if nd>bg*3//4:break
    except Abort:pass
    sp+=nd;pick=T(best[5])
   g=post("/move",{"game":g["game"],"move":pick})
main()

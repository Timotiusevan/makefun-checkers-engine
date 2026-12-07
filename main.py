import json,os,sys,urllib.request,urllib.error
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
ST=[];JP=[]
for s in range(32):
 r=s>>2;f=((s&3)<<1)|(r&1);a=[];c=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   a.append(r1*4+(f1>>1));r2,f2=r1+dr,f1+df
   c.append(r2*4+(f2>>1) if 0<=r2<8 and 0<=f2<8 else -1)
  else:a.append(-1);c.append(-1)
 ST.append(a);JP.append(c)
def D(p):
 return range(4) if p&3==2 else(0,1) if p<3 else(2,3)
def CR(sd,s):
 return s>=28 if sd==0 else s<4
def jmp(b,s,p,pa,ca,out,sd):
 any=0
 for d in D(p):
  l=JP[s][d]
  if l<0 or b[l]:continue
  m=ST[s][d];q=b[m]
  if not q or q>>2==sd:continue
  any=1;b[m]=0;pa.append(l);ca.append(m)
  if p&3==1 and CR(sd,l):out.append((pa[:],ca[:],1))
  else:jmp(b,l,p,pa,ca,out,sd)
  pa.pop();ca.pop();b[m]=q
 if not any and ca:out.append((pa[:],ca[:],0))
def gen(b,sd):
 out=[]
 for s in range(32):
  p=b[s]
  if p and p>>2==sd:
   b[s]=0;jmp(b,s,p,[s],[],out,sd);b[s]=p
 if out:return out
 for s in range(32):
  p=b[s]
  if p and p>>2==sd:
   for d in D(p):
    t=ST[s][d]
    if t>=0 and not b[t]:out.append(([s,t],[],1 if p&3==1 and CR(sd,t) else 0))
 return out
def mk(b,m,sd):
 pa,ca,cr=m;p=b[pa[0]];tk=[b[x] for x in ca]
 for x in ca:b[x]=0
 b[pa[0]]=0;b[pa[-1]]=(sd<<2)|2 if cr else p
 return tk
def un(b,m,sd,tk):
 pa,ca,cr=m
 b[pa[0]]=(sd<<2)|1 if cr else b[pa[-1]];b[pa[-1]]=0
 for x,v in zip(ca,tk):b[x]=v
AV=[0,0,2,4,7,11,16,0];MP=[];KP=[]
for s in range(32):
 r=s>>2;f=((s&3)<<1)|(r&1)
 v=AV[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(1 if f in(0,7) else 0)
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 MP.append(v);KP.append(3*(min(f,7-f)+min(r,7-r))-6)
def ev(b):
 s=0;m=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;k=p&3==2;j=i if p<3 else 31-i
   v=(150+KP[j]) if k else(100+MP[j])
   w=150 if k else 100
   if p<3:s+=v;m+=w
   else:s-=v;m-=w
 t=m*(24-n);s+=t//96 if t>=0 else-((-t)//96)
 return s
class X(Exception):pass
nd=0;B=12000;TT={}
def neg(b,sd,q,d,a,be,ply,it):
 global nd
 nd+=1
 if it and nd>B:raise X
 if q>=40:return 0
 ms=gen(b,sd)
 if not ms:return-100000+ply
 if d<=0 and not ms[0][1]:return ev(b)if sd==0 else-ev(b)
 key=(bytes(b),sd,q);e=TT.get(key);tm=None
 if e:
  if e[0]>=d:
   v=e[1]
   if e[2]==0 or(e[2]==1 and v>=be)or(e[2]==2 and v<=a):return v
  tm=e[3]
 def ok(m):
  if tm and m[0]==tm[0]and m[1]==tm[1]:return(3,0)
  if m[1]:return(2,sum(150 if b[x]&3==2 else 100 for x in m[1]))
  return(1,0)if m[2]else(0,0)
 ms.sort(key=ok,reverse=True)
 a0=a;best=-10**9;bm=None
 for m in ms:
  u=mk(b,m,sd)
  v=-neg(b,sd^1,0 if m[1]else q+1,d-1,-be,-a,ply+1,it)
  un(b,m,sd,u)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:break
 TT[key]=(d,best,0 if a0<best<be else 1 if best>=be else 2,bm)
 return best
def nm(s):
 return F[((s&3)<<1)|((s>>2)&1)]+str((s>>2)+1)
def txt(m):
 return "".join(nm(s)for s in m[0])
def choose(pos,legal):
 f=pos.split();b=[".bB..wW".index(c)for c in f[0]]
 sd=0 if f[1]=="b"else 1;q=int(f[2])
 tx={}
 for m in gen(b,sd):tx[txt(m)]=m
 cand=[tx[t]for t in legal if t in tx]
 if not cand:return legal[0]
 if len(cand)==1:return txt(cand[0])
 global nd,TT
 nd=0;best=cand[0];sc={}
 if len(TT)>250000:TT.clear()
 for d in range(1,30):
  try:
   a=-10**9;cur=None
   for m in cand:
    u=mk(b,m,sd)
    v=-neg(b,sd^1,0 if m[1]else q+1,d-1,-10**9,-a,1,d>1)
    un(b,m,sd,u);sc[txt(m)]=v
    if v>a:a=v;cur=m
  except X:break
  if cur is None:break
  best=cur
  cand.sort(key=lambda m:-sc.get(txt(m),0))
  if a>99000:break
 return txt(best)
def post(p,body):
 r=urllib.request.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r)as x:return json.load(x)
 except urllib.error.HTTPError as e:sys.exit(p+": HTTP "+str(e.code))
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})

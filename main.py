import os,json,urllib.request as u
N=9000
D=12
def F(i):return (i%4)*2+(i//4)%2
def R(i):return i//4
def I(f,r):return r*4+(f-(r&1))//2 if 0<=f<8 and 0<=r<8 and (f+r)%2==0 else -1
NB=[]
for i in range(32):
 f=F(i);r=R(i)
 NB.append([(I(f+1,r+1),I(f+2,r+2)),(I(f-1,r+1),I(f-2,r+2)),(I(f+1,r-1),I(f+2,r-2)),(I(f-1,r-1),I(f-2,r-2))])
def DS(p):return (0,1) if p==1 else (2,3) if p==3 else (0,1,2,3)
def MD(a,z):return I((F(a)+F(z))//2,(R(a)+R(z))//2)
def cp(b,i,p,pa,ou):
 g=0
 for d in DS(p):
  x,y=NB[i][d]
  if x<0 or y<0 or b[y] or not b[x] or (b[x]<3)==(p<3):continue
  g=1;q=b[:];q[i]=0;q[x]=0;r=y//4
  if (p==1 and r==7) or (p==3 and r==0):q[y]=p+1;ou.append(pa+(y,));continue
  q[y]=p;cp(q,y,p,pa+(y,),ou)
 if not g and len(pa)>1:ou.append(pa)
def gn(b,s):
 c=[];q=[]
 for i,p in enumerate(b):
  if p==0 or (p<3)!=(s==0):continue
  t=[];cp(b,i,p,(i,),t);c+=t
  if not t:
   for d in DS(p):
    x,y=NB[i][d]
    if x>=0 and b[x]==0:q.append((i,x))
 return c or q
def ap(b,m):
 q=b[:];p=q[m[0]];q[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(F(a)-F(z))==2:q[MD(a,z)]=0
 r=R(m[-1])
 if p==1 and r==7:p=2
 if p==3 and r==0:p=4
 q[m[-1]]=p
 return q
def ev(b,s):
 c=0;n=0
 for i,p in enumerate(b):
  if not p:continue
  n+=1;v=100 if p in(1,3) else 130;r=R(i)
  if p==1:v+=r*3
  elif p==3:v+=(7-r)*3
  else:v+=7-abs(F(i)-3)-abs(r-3)
  if (p==1 and r==0) or (p==3 and r==7):v-=4
  c+=v if p<3 else -v
 c=c*(48-n)//24
 return c if s==0 else -c
TT={}
KL=[[0,0] for _ in range(80)]
NN=[0]
class X(Exception):pass
def ok(m,b,t,pl):
 if m==t:return (0,0,0)
 if len(m)>1 and abs(R(m[0])-R(m[1]))==2:
  q=b[MD(m[0],m[1])]
  return (1,-(130 if q in(2,4) else 100),-len(m))
 r=R(m[-1])
 if (b[m[0]]==1 and r==7) or (b[m[0]]==3 and r==0):return (2,0,0)
 if m in KL[pl]:return (3,0,0)
 return (4,0,0)
def qs(b,s,a,be,pl):
 NN[0]+=1
 if NN[0]>N:raise X
 if pl>64:return ev(b,s)
 c=[]
 for i,p in enumerate(b):
  if p==0 or (p<3)!=(s==0):continue
  t=[];cp(b,i,p,(i,),t);c+=t
 if not c:return ev(b,s)
 c.sort(key=lambda m:(-(130 if b[MD(m[0],m[1])] in(2,4) else 100),-len(m)))
 v=-10**9
 for m in c:
  v=max(v,-qs(ap(b,m),1-s,-be,-a,pl+1))
  if v>a:a=v
  if a>=be:break
 return v
def sr(b,s,d,a,be,pl):
 NN[0]+=1
 if NN[0]>N:raise X
 if d<=0:return qs(b,s,a,be,pl)
 k=(tuple(b),s,d);e=TT.get(k)
 if e:
  if e[2]==0:return e[0]
  if e[2]==1 and e[0]>=be:return e[0]
  if e[2]==2 and e[0]<=a:return e[0]
 ms=gn(b,s)
 if not ms:return -99999+pl
 ms.sort(key=lambda m:ok(m,b,e[1] if e else None,pl))
 ao=a;v=-10**9;bm=ms[0]
 for m in ms:
  w=-sr(ap(b,m),1-s,d-1,-be,-a,pl+1)
  if w>v:v=w;bm=m
  if w>a:a=w
  if a>=be:
   TT[k]=(v,bm,1)
   if pl<80 and not(len(m)>1 and abs(R(m[0])-R(m[1]))==2):
    KL[pl][1]=KL[pl][0];KL[pl][0]=m
   return v
 TT[k]=(v,bm,0 if v>ao else 2)
 return v
def best(b,s):
 NN[0]=0
 ms=gn(b,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 bm=ms[0]
 try:
  for d in range(1,D+1):
   sr(b,s,d,-10**9,10**9,0)
   bm=TT[(tuple(b),s,d)][1]
 except X:pass
 return bm
def nm(i):return chr(97+F(i))+str(R(i)+1)
def s2m(m):return ''.join(nm(i) for i in m)
MP={'.':0,'b':1,'B':2,'w':3,'W':4}
def ps(t):
 x=t.split()
 return [MP[c] for c in x[0]],0 if x[1]=='b' else 1
if __name__=='__main__':
 U=os.environ['MAKEFUN_ENV_URL']
 def po(r,o):
  q=u.Request(U+r,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
  return json.loads(u.urlopen(q).read())
 while True:
  g=po('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   b,s=ps(g['position'])
   m=best(b,s)
   lg=g.get('legal_moves') or []
   mv=s2m(m) if m else None
   if mv not in lg:mv=lg[0] if lg else None
   if not mv:
    po('/resign',{'game':g['game']});break
   try:g=po('/move',{'game':g['game'],'move':mv})
   except Exception:
    ok_=0
    for a in lg:
     if a==mv:continue
     try:g=po('/move',{'game':g['game'],'move':a});ok_=1;break
     except Exception:pass
    if not ok_:break

import json,os,sys,urllib.request as q
E=os.environ.get('MAKEFUN_ENV_URL','')
F='abcdefgh'
R=(1,1,-1,-1);C=(-1,1,-1,1)
S=[-1]*128;J=[-1]*128
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1)
 for d in range(4):
  a=R[d];b=C[d];x=r+a;y=f+b
  S[i*4+d]=x*4+y//2 if 0<=x<8 and 0<=y<8 else -1
  x=r+2*a;y=f+2*b;J[i*4+d]=x*4+y//2 if 0<=x<8 and 0<=y<8 else -1
AM=(0,1,2,3,5,7,9);AE=(0,4,8,13,19,26,34)
K=(0,1,2,3);DR=((),(0,1),K,(2,3),K)
BUD=17500
TT={};ND=[0];KL=[[0,0] for _ in range(80)]
class T(Exception):pass
def jmp(b,s,q,pa,ca,o):
 p=b[q];f=0
 for d in DR[p]:
  m=S[q*4+d];l=J[q*4+d]
  if m>=0 and l>=0:
   v=b[m]
   if v and v//3!=s and not b[l]:
    f=1
    if p%2 and (l>=28 if s==0 else l<4):o.append((pa+(l,),ca+((m,v),)))
    else:b[q]=0;b[m]=0;b[l]=p;jmp(b,s,l,pa+(l,),ca+((m,v),),o);b[q]=p;b[m]=v;b[l]=0
 if not f and ca:o.append((pa,ca))
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:jmp(b,s,i,(i,),(),c)
 return c or [((i,t),()) for i,p in enumerate(b) if p and p//3==s for d in DR[p] for t in (S[i*4+d],) if t>=0 and not b[t]]
def do(b,m):
 a,c=m;p=b[a[0]];b=b[:];b[a[0]]=0
 for x,v in c:b[x]=0
 e=a[-1];b[e]=p+1 if p%2 and (e>=28 if p<3 else e<4) else p
 return b
def ev(b,s,mo=1):
 C=[0]*5;mg=eg=0
 for i,p in enumerate(b):
  if not p:continue
  C[p]+=1
  w=p>2;r=i//4;f=(i%4)*2+(r&1);g=1 if w else -1
  if p%2==0:
   v=2*(min(f,7-f)+min(r,7-r));mg+=g*v;eg+=g*v
  else:
   a=r if not w else 7-r;mg+=g*(AM[a]+(5 if i in(13,14,17,18) else 0));eg+=g*AE[a]
 n=sum(C[1:]);bm,bk,wm,wk=C[1],C[2],C[3],C[4]
 kv=(125*n+150*(24-n))//24;mt=(wm-bm)*100+(wk-bk)*kv
 for i in (0,1,2,3):
  v=9 if i in(1,3) else 3
  if b[i]==1 and wm:mg-=v
  if b[31-i]==3 and bm:mg+=v
 sc=mt+(mg*n+eg*(24-n))//24
 if n<=10 and abs(mt)>=100:
  sg=1 if mt>0 else -1;sc+=mt*(24-n)//48
  for i,p in enumerate(b):
   if p and p%2==0 and p//3!=(1 if mt>0 else 0) and i in(3,7,24,28):sc-=sg*8
 if mo:sc+=(len(gen(b,s))-len(gen(b,1-s)))*2+2
 return sc if s==1 else -sc
def qs(b,s,a,be,pl,qd,mv):
 ND[0]+=1
 if ND[0]>BUD:raise T
 if not mv:return -100000+pl
 v=ev(b,s,1 if qd==8 else 0)
 if v>=be:return be
 if v>a:a=v
 if qd<=0:return a
 cs=[m for m in mv if m[1]]
 if not cs:return a
 cs.sort(key=lambda m:-len(m[1]))
 for m in cs:
  c=do(b,m);v=-qs(c,1-s,-be,-a,pl+1,qd-1,gen(c,1-s))
  if v>=be:return be
  if v>a:a=v
 return a
def ab(b,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>BUD:raise T
 mv=gen(b,s)
 if not mv:return -100000+pl
 if d<=0:return qs(b,s,a,be,pl,8,mv)
 k=(bytes(b),s);e=TT.get(k);tm=None
 if e and e[0]>=d:
  tm=e[3]
  if e[2]==0 or (e[2]==1 and e[1]>=be) or (e[2]==2 and e[1]<=a):return e[1]
 def ky(m):
  if m==tm:return 10**7
  pa,ca=m;v=len(ca)*1000+sum(x%2==0 and 2 or 1 for _,x in ca)
  if not ca:
   f=pa[0]*32+pa[-1]
   if f in KL[pl]:v+=4000
  return v
 mv.sort(key=ky,reverse=True)
 bs=-10**9;bm=mv[0];al=a
 for m in mv:
  v=-ab(do(b,m),1-s,d-1,-be,-a,pl+1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:
   if not m[1]:
    f=m[0][0]*32+m[0][-1]
    if f!=KL[pl][0]:KL[pl][1]=KL[pl][0];KL[pl][0]=f
   break
 TT[k]=(d,bs,2 if bs<=al else 1 if bs>=be else 0,bm)
 return bs
def search(b,s):
 mv=gen(b,s)
 if len(mv)==1:return mv[0]
 ND[0]=0;TT.clear()
 best=mv[0]
 for d in range(2,40):
  try:
   a=-10**9;c=best
   for m in mv:
    v=-ab(do(b,m),1-s,d-1,-10**9,10**9,1)
    if v>a:a=v;c=m
   if a>90000:best=c;break
   best=c
   mv.sort(key=lambda m:0 if m==best else 1)
  except T:break
 return best
def post(p,y):
 r=q.Request(E+p,data=json.dumps(y).encode(),headers={'content-type':'application/json'})
 try:
  with q.urlopen(r) as z:return json.load(z)
 except Exception as e:sys.exit(e)
def choose(po,lg):
 b=[0]*32;f=po.split()
 for i,c in enumerate(f[0]):b[i]='.bBwW'.index(c)
 s=0 if f[1]=='b' else 1
 m=search(b,s)
 t=''.join(F[(i%4)*2+(i//4&1)]+str(i//4+1) for i in m[0])
 return t if t in lg else lg[0]
if __name__=='__main__':
 if not E:sys.exit(1)
 while 1:
  g=post('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   g=post('/move',{'game':g['game'],'move':choose(g['position'],g['legal_moves'])})

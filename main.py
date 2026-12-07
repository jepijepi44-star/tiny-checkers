import json,os,sys,urllib.request as u
E=os.environ['MAKEFUN_ENV_URL']
F='abcdefgh'
def X(a,b):return a*4+(b-a%2)//2
U=[[]for _ in range(32)];D=[[]for _ in range(32)];P=[[]for _ in range(32)];Q=[[]for _ in range(32)]
for i in range(32):
 r,c=i//4,i%4;f=2*c+r%2
 if r<7:
  if f>0:U[i].append(X(r+1,f-1))
  if f<7:U[i].append(X(r+1,f+1))
 if r>0:
  if f>0:D[i].append(X(r-1,f-1))
  if f<7:D[i].append(X(r-1,f+1))
 if r<6:
  if f>1:P[i].append((X(r+1,f-1),X(r+2,f-2)))
  if f<6:P[i].append((X(r+1,f+1),X(r+2,f+2)))
 if r>1:
  if f>1:Q[i].append((X(r-1,f-1),X(r-2,f-2)))
  if f<6:Q[i].append((X(r-1,f+1),X(r-2,f+2)))
A=[P[i]+Q[i]for i in range(32)]
N=0;B=35000;T={};K=[[]for _ in range(64)];H={}
class O(Exception):pass
def G(b,s,j=0):
 o=[]
 def J(x,i,p,t,v):
  a=0
  for m,l in(P[i] if s==0 else Q[i])if p&1 else A[i]:
   q=x[m]
   if q and(q-1)//2!=s and not x[l]:
    a=1;c=bytearray(x);c[i]=0;c[m]=0;r=l//4;w=v+(100 if q&1 else 180)
    if p&1 and r==7-s*7:c[l]=p+1;o.append((t+(l,),bytes(c),w))
    else:c[l]=p;J(bytes(c),l,p,t+(l,),w)
  if not a and len(t)>1:o.append((t,x,v))
 for i,p in enumerate(b):
  if p and(p-1)//2==s:J(b,i,p,(i,),0)
 if o or j:return o
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   for t in(U[i] if s==0 else D[i])if p&1 else U[i]+D[i]:
    if not b[t]:
     c=bytearray(b);c[i]=0;r=t//4;c[t]=p+1 if p&1 and r==7-s*7 else p;o.append(((i,t),bytes(c),0))
 return o
def V(b,s):
 m=0;t=0;n=0;A=b'\x00\x00\x02\x04\x07\x0b\x10\x00'
 for i,p in enumerate(b):
  if p:
   n+=1;r=i//4;f=(i%4)*2+r%2
   if p>2:r=7-r;f=7-f
   g=1-(p>2)*2
   if p&1:m+=100*g;t+=g*(A[r]+(3*(2<=r<=5 and 2<=f<=5))-(f%7==0)+(8*(r==0 and f in(2,6))))
   else:m+=130*g;t+=g*(3*(min(f,7-f)+min(r,7-r))-6)
 t=m+t+m*(24-n)//96
 return t if s==0 else-t
def Z(b,s,a,e,y,q=0):
 global N;N+=1
 if N>B:raise O
 if q>=40:return 0
 v=V(b,s)
 if v>=e:return e
 if v>a:a=v
 c=G(b,s,1)
 for t,nb,x in c:
  v=-Z(nb,1-s,-e,-a,y+1,0 if x else q+1)
  if v>a:a=v
  if a>=e:break
 if not c and not any(not b[t]for i,p in enumerate(b)if p and(p-1)//2==s for t in((U[i] if s==0 else D[i])if p&1 else U[i]+D[i])):return-99999+y
 return a
def S(b,s,d,a,e,y,q=0):
 global N;N+=1
 if N>B:raise O
 if q>=40:return 0
 if d<=0:return Z(b,s,a,e,y,q)
 k=(b,s,d)
 if k in T:
  z,fl,m=T[k]
  if fl==0:return z
  if fl==1 and z>=e:return z
  if fl==2 and z<=a:return z
 g=G(b,s)
 if not g:return-99999+y
 m=T[k][2]if k in T else None
 g.sort(key=lambda x:(x[0]!=m,x[0]not in K[y],-H.get((x[0][0],x[0][-1]),0),-x[2]))
 w=-99999;bm=g[0][0];ao=a
 for n,(t,nb,c) in enumerate(g):
  r=d-2 if n>2 and d>2 and not c else d-1
  v=-S(nb,1-s,r,-e if n<1 else -a-1,-a,y+1,0 if c else q+1)
  if n and a<v<e:v=-S(nb,1-s,d-1,-e,-a,y+1,0 if c else q+1)
  if v>w:w=v;bm=t
  if w>a:a=w
  if a>=e:
   if not c:
    if t not in K[y]:K[y].insert(0,t);del K[y][2:]
    H[(t[0],t[-1])]=H.get((t[0],t[-1]),0)+d*d
   break
 if len(T)>150000:T.clear()
 T[k]=(w,2 if w<=ao else 1 if w>=e else 0,bm)
 return w
def C(b,s,n=0):
 global N;N=0
 g=G(b,s)
 if not g:return None
 if len(g)==1:return g[0][0]
 W={};bm=g[0][0]
 for d in range(1,17):
  try:
   a=-999999;cm=bm;cv=-999999
   for t,nb,c in g:
    v=-S(nb,1-s,d-1,-999999,-a,1,0 if c else n+1)
    W[t]=v
    if v>cv:cv=v;cm=t
    if v>a:a=v
   bm=cm;g.sort(key=lambda x:-W.get(x[0],-999999))
  except O:break
 return bm
def R(p,y):
 try:
  q=u.Request(E+p,data=json.dumps(y).encode(),headers={'Content-Type':'application/json'})
  with u.urlopen(q)as r:return json.load(r)
 except Exception:return None
def nm(i):
 r=i//4;f=(i%4)*2+r%2;return F[f]+str(r+1)
def parse(pos):
 p,s,n=pos.split();return bytes(map('.bBwW'.find,p)),0 if s=='b' else 1,int(n)
while 1:
 g=R('/game',{})
 if not g or g.get('status')=='done':break
 while g.get('status')=='your_move':
  b,s,n=parse(g['position']);m=C(b,s,n)
  mv=''.join(nm(i)for i in m)if m else g['legal_moves'][0]
  if mv not in g['legal_moves']:mv=g['legal_moves'][0]
  h=R('/move',{'game':g['game'],'move':mv})
  if h is None:h=R('/move',{'game':g['game'],'move':g['legal_moves'][0]})
  if h is None:sys.exit(1)
  g=h

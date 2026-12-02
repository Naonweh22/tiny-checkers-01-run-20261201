import json,os,sys,urllib.request as r
E=os.environ["MAKEFUN_ENV_URL"]
R=[i//4 for i in range(32)]
F=[(i&3)*2+(i//4&1)for i in range(32)]
A=(1,1,-1,-1)
D=(-1,1,-1,1)
def h(s,d,n):
 x=R[s]+n*A[d];y=F[s]+n*D[d]
 return x*4+(y//2)if 0<=x<8 and 0<=y<8 else -1
S=[[h(s,d,1)for d in range(4)]for s in range(32)]
J=[[h(s,d,2)for d in range(4)]for s in range(32)]
V=(0,0,2,4,7,11,16,0)
P=[];Q=[]
for z in range(32):
 i=R[z];c=F[z]
 P.append(V[i]+(3 if 2<=i<=5 and 2<=c<=5 else 0)-(c in(0,7))+((0,0,8,0,4,0,8,0)[c]if i==0 else 0));Q.append(3*(min(c,7-c)+min(i,7-i))-6)
T={}
class Z(Exception):pass
def w(z,q):return q>=28 if z==0 else q<4
def j(a,s,k,f,l,o,t,p,m,z):
 y=0
 for d in range(f,l+1):
  g=J[s][d]
  if g<0 or o>>g&1:continue
  u=S[s][d]
  if not t>>u&1:continue
  y=1;v=p|1<<u
  if not k and w(z,g):m.append(a|g<<5|1<<10|v<<11)
  else:j(a,g,k,f,l,o&~(1<<u),t&~(1<<u),v,m,z)
 if not y and p:m.append(a|s<<5|p<<11)
def g(b,W,k,z):
 u=b if z==0 else W;t=W if z==0 else b;o=b|W;m=[]
 x=u
 while x:
  l=x&-x;s=l.bit_length()-1;x^=l
  K=k>>s&1;f=0 if K or z==0 else 2;e=3 if K or z else 1
  j(s,s,K,f,e,o^l,t,0,m,z)
 if m:return m
 x=u
 while x:
  l=x&-x;s=l.bit_length()-1;x^=l
  K=k>>s&1;f=0 if K or z==0 else 2;e=3 if K or z else 1
  for d in range(f,e+1):
   v=S[s][d]
   if v>=0 and not o>>v&1:m.append(s|v<<5|(1<<10 if not K and w(z,v)else 0))
 return m
def v(b,W,k,z,f):
 a=f&31;t=f>>5&31;c=f>>10&1;d=f>>11
 if z==0:u=(b&~(1<<a))|1<<t;o=W&~d
 else:o=(W&~(1<<a))|1<<t;u=b&~d
 h=(k&~(1<<a))&~d
 if c or k>>a&1:h|=1<<t
 return u,o,h
def e(b,W,k,z):
 a=0;p=0;n=0;m=b
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;n+=1
  if k>>s&1:a+=200;p+=Q[s]
  else:a+=100;p+=P[s]
 m=W
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;n+=1
  if k>>s&1:a-=200;p-=Q[31-s]
  else:a-=100;p-=P[31-s]
 q=a+p+int(a*(24-n)/96)
 return q if z==0 else -q
def o(m,b,W,k,z,t):
 h=(W if z==0 else b)&k
 def K(f):
  d=f>>11;v=0
  while d:
   l=d&-d;s=l.bit_length()-1;d^=l;v+=200 if h>>s&1 else 100
  if f==t:v+=10000
  if f>>10&1:v+=30
  return -v
 m.sort(key=K)
def s(b,W,k,z,D,a,B,p):
 global n
 n+=1
 if n>U:raise Z
 y=b|W<<32|k<<64|z<<96
 e_=T.get(y);t=0
 if e_:
  if e_[0]>=D and(e_[2]==0 or e_[2]==1 and e_[1]>=B or e_[2]==2 and e_[1]<=a):return e_[1]
  t=e_[3]
 m=g(b,W,k,z)
 if not m:return p-100000
 if D<=0:
  if not any(f>>11 for f in m):return e(b,W,k,z)
  q=e(b,W,k,z)
  if q>=B:return B
  if q>a:a=q
  D=0
 o(m,b,W,k,z,t)
 X=-100000;F=m[0];a0=a
 for f in m:
  if D<=0 and not f>>11:continue
  u,o_,w_=v(b,W,k,z,f)
  q=-s(u,o_,w_,z^1,D-1,-B,-a,p+1)
  if q>X:X=q;F=f
  if q>a:a=q
  if a>=B:break
 T[y]=(D,X,2 if X<=a0 else 1 if X>=B else 0,F)
 return X
def y(t):
 s,z,q=t.split();b=W=k=0
 for i,ch in enumerate(s):
  if ch in"bB":b|=1<<i
  if ch in"wW":W|=1<<i
  if ch in"BW":k|=1<<i
 return b,W,k,0 if z=="b" else 1
def x(t,b,W,k,z):
 q=[t[i:i+2]for i in range(0,len(t),2)]
 a=(ord(q[0][1])-49)*4+((ord(q[0][0])-97)>>1)
 e=(ord(q[-1][1])-49)*4+((ord(q[-1][0])-97)>>1)
 d=0
 for u,v in zip(q,q[1:]):
  if abs(int(v[1])-int(u[1]))==2:d|=1<<((ord(v[1])+ord(u[1]))//2-49)*4+(((ord(v[0])+ord(u[0]))//2-97)>>1)
 return a|e<<5|((1<<10)if not k>>a&1 and w(z,e)else 0)|d<<11
def H(p,b):
 try:
  with r.urlopen(E+p,json.dumps(b).encode())as f:return json.load(f)
 except Exception:return None
def C(g):
 global T,n,U
 b,W,k,z=y(g["position"])
 L=g["legal_moves"]
 if len(L)==1:return L[0]
 p=[x(t,b,W,k,z)for t in L]
 M={m:t for m,t in zip(p,L)}
 o(p,b,W,k,z,0)
 f=p[0];n=0;U=16800+(24-(b|W).bit_count())*840
 if len(T)>2e5:T={}
 for d in range(1,13):
  try:
   X=-100000;a=-100000;F=f
   for m in p:
    u,o_,w_=v(b,W,k,z,m)
    q=-s(u,o_,w_,z^1,d-1,-100000,-a,1)
    if q>X:X=q;F=m
    if q>a:a=q
   f=F
  except Z:break
 return M[f]
if __name__=="__main__":
 while 1:
  q=H("/game",{})
  if not q or q["status"]=="done":break
  while q["status"]=="your_move":
   try:m=C(q)
   except Exception as _:m=q["legal_moves"][0];print(_,file=sys.stderr)
   u=H("/move",{"game":q["game"],"move":m})
   if u is None:u=H("/move",{"game":q["game"],"move":q["legal_moves"][0]})
   if u is None:sys.exit(1)
   q=u

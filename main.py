import json,math,os
L=math.log
def f(d):
 z=[L(v)for v in d if v];n=len(z)
 if n<2:return 0,z[0],1
 x=(n-1)/2;b=12*sum((i-x)*v for i,v in enumerate(z))/n/(n*n-1);return b,sum(z)/n+b*x,n
for e in os.listdir('/input'):
 G=[(*g.values(),)for g in json.load(open('/input/'+e))['games']];S=sorted(f(d)[0]for*_,v,A,E,a,d in G if v>=25e3 and len(d)>6 and all(d));m=len(S);t=m//5;T=S[t:m-t or m];p=sum(T)/len(T)if T else 0;C=[]
 for k,*_,v,A,E,a,d in G:
  z=[x for x in d if x]
  if v>=25e3 or not z or a<5 and z[0]>1600 or any(x and y>2.6*x for x,y in zip(d,d[1:])):continue
  b,h,n=f(d);F=L(A/v+.005);E=L(E+1);N=L((1e5-v)/30)-h;w=b*(n-2)/(n+.5)if n>2 else 0;u=max(-.2,min(.28,w))
  q=.17+15.7*p+.31*F+.43*E-.3*L(a+1)-N if a<5 else-.11+3.8*p+2.2*w+5.25*u+13*u*u+.04*sum(y>x for x,y in zip(z,z[1:]))/max(n-1,1)+.23*F+.26*E-N
  C.append((-q,k))
 C.sort();json.dump([]if m>4 and(p<-.017 or p<-.013 and(not C or -C[0][0]<-.1))else[k for _,k in C[:4 if m<5 else 10 if p>.014 else max(4,min(7,sum(-q>-.45 for q,_ in C[:7])))if p>-.002 else 2+(sum(-q>.15 for q,_ in C[:3])>2)]],open('/output/'+e[:-3]+'.out','w'))
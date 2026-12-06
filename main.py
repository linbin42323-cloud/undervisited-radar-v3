import math,os,json
for f in os.listdir('/input'):
 g=[(*x.values(),)for x in json.load(open('/input/'+f))['games']];r=sorted(sum(d[7:])/sum(d[:7])for*_,v,a,e,m,d in g if d[7:]and d[0]);p=math.log(r[len(r)//2])if r else 1;c=[]
 for k,*_,v,a,e,m,d in g:
  z=[math.log(x)for x in d if x];n=len(z)
  if p>-.1 and v<25e3 and n and(m>4 or d[-n]<2e3)and all(z[i]-z[i-1]<1 for i in range(1,n)):b=6*sum((2*i+1-n)*z[i]for i in range(n))/(n**3-n or 1);w=min(.3,b-2*b/n);c+=[(math.log(1e5-v)-sum(z)/n-b*(n-1)/2-.3*math.log((a/v+.01)*(e+1))-(2*p+.3-.3*math.log(m+1)if m<5 else .5*p+w*(7+12*max(0,w))),k)]
 json.dump([k for q,k in sorted(c)[:10]if q<4],open('/output/'+f[:-2]+'out','w'))
import json,os,re,sys
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
W=re.compile(r'[^\W_]+').findall
F=("Tell me more, I am here to listen.","Take your time, I am right here with you.")
N=lambda w:w!='I'and w[0].isupper()
try:i=sorted(x for x in os.listdir('/input')if x.endswith('.in'))[0]
except Exception:i=''
if i:
 d=json.load(open('/input/'+i,encoding='utf-8'));os.makedirs('/output',exist_ok=True);o=open('/output/'+i[:-3]+'.out','w')
else:d=json.load(sys.stdin);o=sys.stdout
n=d['name'];m=d['mood'];h=d['history'];s=d['message']
g={w.lower()for w in W(s)if len(w)>2}
r=[]
for l in h:
 if l.startswith('user: '):
  a=W(l[6:])
  if any(len(w)>2 and w.lower()in g for w in a):r+=[w for w in a if N(w)and w not in r]
p=['Oh '+n+', '+M[m]+'.']
if r:p.append('I remember '+(', '.join(r[:-1])+' and '+r[-1]if len(r)>1 else r[0])+'.')
p.append(F[len(s)%2])
t=' '.join(p)
if len(t)>400:t=' '.join(p[:-1])
if len(t)>400:t=n+', '+M[m]+'.'+(' I remember '+', '.join(r)+'.'if r else'')
e=[]
for w in W(s):
 if N(w)and w not in e:e.append('mentioned '+w)
o.write(json.dumps({'reply':t,'remember':e})+'\n')

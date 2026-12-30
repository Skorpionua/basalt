# Conversations of about 36,000 tokens take turns on two slots, so nearly every request displaces another one. TALKS and TURNS set the load.
import os,json,sys,time,hashlib,urllib.request,random
O=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 26000; B='http://127.0.0.1:18990'
def post(m):
    b=dict(model='qwen4',max_tokens=120,temperature=0,messages=m,chat_template_kwargs={'enable_thinking':False})
    r=urllib.request.Request(B+'/v1/chat/completions',json.dumps(b).encode(),{'Content-Type':'application/json'}); return json.load(urllib.request.urlopen(r,timeout=60))
W=['river','stone','market','letter','winter','engine','garden','captain','number','window','silver','bridge','music','paper','forest','signal']
def text(seed,n): r=random.Random(seed); return ' '.join(r.choice(W)+(str(r.randrange(100)) if r.random()<.2 else '') for _ in range(n))
talk=[[{'role':'system','content':f'You are assistant {i}. Answer briefly.'},{'role':'user','content':text(i,N)+'\n\nWhich words repeat most? One sentence.'}] for i in range(int(os.environ.get("TALKS","4")))]
rows=[]; t0=time.time()
for turn in range(int(os.environ.get("TURNS","6"))):
    for i,m in enumerate(talk):
        s=time.time(); d=post(m); a=d['choices'][0]['message'].get('content') or ''; u=d['usage']
        rows.append(dict(turn=turn,talk=i,s=round(time.time()-s,3),prompt=u['prompt_tokens'],out=u['completion_tokens'],sha=hashlib.sha256(a.encode()).hexdigest()[:10]))
        m+=[{'role':'assistant','content':a},{'role':'user','content':text(1000*turn+i,150)+f'\n\nQuestion {turn}: name one more word from the text above.'}]
json.dump(rows,open(O+'/rows.json','w'),indent=0); print('requests',len(rows),'in',round(time.time()-t0,1),'s; prompt',rows[0]['prompt'],'..',rows[-1]['prompt'])

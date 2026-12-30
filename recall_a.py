# The replies in the history are fixed, so every run sends the same requests. Each one asks for the start code and the code of a random earlier turn.
import json,sys,time,hashlib,urllib.request,random
O=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 20000; B='http://127.0.0.1:18990'
def post(m):
    b=dict(model='qwen4',max_tokens=60,temperature=0,messages=m,chat_template_kwargs={'enable_thinking':False})
    r=urllib.request.Request(B+'/v1/chat/completions',json.dumps(b).encode(),{'Content-Type':'application/json'}); return json.load(urllib.request.urlopen(r,timeout=60))
W=['river','stone','market','letter','winter','engine','garden','captain','number','window','silver','bridge','music','paper','forest','signal']
ALL=[]
for SEED in range(int(sys.argv[3]),int(sys.argv[3])+5):
    rn=random.Random(SEED)
    def text(n): return ' '.join(rn.choice(W) for _ in range(n))
    code=lambda: ''.join(rn.choice('ABCDEFGHKLMNPRSTUVWXYZ') for _ in range(3))+str(rn.randrange(100,999))
    talks=[]
    for i in range(4):
        c={'start':code()}; m=[{'role':'system','content':f'You are assistant {i}. Answer only with the codes asked for, separated by a space.'},{'role':'user','content':text(N//2)+f'\nThe start code is {c["start"]}.\n'+text(N//2)+'\n\nReply with the word ready.'}]
        talks.append((m,c))
    rows=[]; ok=0
    for m,c in talks: post(m); m.append({'role':'assistant','content':'ready'})
    for turn in range(1,6):
        for i,(m,c) in enumerate(talks):
            c[turn]=code(); back=rn.randrange(1,turn+1)
            m.append({'role':'user','content':text(120)+f'\nThe code of turn {turn} is {c[turn]}.\n'+text(60)+f'\n\nGive the start code and the code of turn {back}.'})
            a=post(m)['choices'][0]['message'].get('content') or ''; want=f'{c["start"]} {c[back]}'
            rows.append(dict(turn=turn,talk=i,back=back,want=want,got=a.strip())); ok+=(a.split()==want.split())
            m.append({'role':'assistant','content':want})
    bad=[r for r in rows if r['got'].split()!=r['want'].split()]; ALL+=[dict(r,seed=SEED) for r in rows]
    print(SEED,f'right {ok} of {len(rows)}',[(r['turn'],r['talk'],r['want'],r['got']) for r in bad],flush=True)
json.dump(ALL,open(O+'/rows.json','w'),indent=0)

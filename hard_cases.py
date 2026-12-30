# Hard cases on two slots: a rewritten reply, an edit in the middle, two branches at once, many turns in a row, a cancelled read.
import json,sys,time,urllib.request,random,threading,socket
B='http://127.0.0.1:18990'; rn=random.Random(77)
W=['river','stone','market','letter','winter','engine','garden','captain','number','window','silver','bridge','music','paper','forest','signal']
text=lambda n:' '.join(rn.choice(W) for _ in range(n))
def post(m,tok=60,think=False,timeout=60):
    b=dict(model='qwen4',max_tokens=tok,messages=m,chat_template_kwargs={'enable_thinking':think})
    r=urllib.request.Request(B+'/v1/chat/completions',json.dumps(b).encode(),{'Content-Type':'application/json'})
    return json.load(urllib.request.urlopen(r,timeout=timeout))['choices'][0]['message'].get('content') or ''
new=lambda i,n=12000:[{'role':'system','content':f'Assistant {i}. Answer briefly.'},{'role':'user','content':text(n)+'\n\nName one word from the text.'}]
def turn(m,think=False,tok=60): a=post(m,tok,think); m+=[{'role':'assistant','content':a},{'role':'user','content':text(90)+'\n\nName another word.'}]
A,Z,C=new(1),new(2),new(3)
for m in (A,Z,C,A,Z,C): turn(m)
for _ in range(2):                                   # the client rewrites the reply
    A[-2]={'role':'assistant','content':text(8)}; turn(A); turn(Z); turn(C)
A2=A[:3]+[{'role':'user','content':text(200)+'\n\nAnother question.'}]; turn(A2); turn(Z); turn(A); turn(C); turn(A2)   # an edit in the middle
b1=[dict(x) for x in Z]; b2=[dict(x) for x in Z]; b1[-1]={'role':'user','content':text(150)}; b2[-1]={'role':'user','content':text(150)}
for _ in range(2):                                   # two branches of one conversation at once, then both are displaced
    t=[threading.Thread(target=turn,args=(x,False,150)) for x in (b1,b2)]; [x.start() for x in t]; [x.join() for x in t]
    t=[threading.Thread(target=turn,args=(x,False,150)) for x in (A,C)]; [x.start() for x in t]; [x.join() for x in t]
for _ in range(9): turn(C)                           # many turns in a row
turn(A); turn(Z); turn(C)
for _ in range(3): turn(A,True,300); turn(Z,True,300); turn(C)   # with reasoning: the next turn does not start at the end
m=C[:-1]+[{'role':'user','content':text(9000)}]        # the client cancels the read
try: post(m,timeout=0.8)
except Exception as e: print('read cancelled:',type(e).__name__)
time.sleep(1)
for x in (A,C,Z,C,A): turn(x)
print('done'); json.dump([],open(sys.argv[1]+'/rows.json','w'))

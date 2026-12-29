"""Four diagrams for the latency test article, page order. Wide and tall use the same strings."""
from svgkit import *
from dns_figs import rb,mt,mk
L1='Round trip time: a request travels from your device to a server and the reply travels back; the test times both legs together'
L2='Two connections with the same average delay: one is steady and one jumps around, which is jitter'
L3='Latency is delay, ping is one way of measuring it, jitter is how much it varies, and loss is data that never arrives'
L4='Delay adds up along the path from your device through Wi-Fi, router, provider and distance to the server'
S1=[30,32,30,31,32]; S2=[10,60,12,58,15]
def fig1(t):
    s=DEFS
    if t:
        s+=rb(60,8,240,60,['Your device','sends a request'],sz=12.5)+ln(180,68,180,104)+rb(60,104,240,60,['Server','sends the reply'],acc=True,sz=12.5)+ln(180,164,180,200)+rb(60,200,240,60,['Your device','stops the clock'],sz=12.5)+mt(180,286,['Latency here means','the whole round trip.'],12)
        return mk('360 330',s,L1,True)
    for i,c in enumerate((['Your device','sends a request'],['Server','sends the reply'],['Your device','stops the clock'])):
        s+=rb(8+i*218,16,188,70,c,acc=(i==1),sz=12.5)
        if i<2: s+=ln(196+i*218,51,226+i*218,51)
    return mk('640 158',s+mt(320,122,['Latency here means','the whole round trip.'],12),L1)
def bars(x,y,vals,title,w):
    s=tx(x+w/2,y,title,12.5); bw=w/len(vals)
    for i,v in enumerate(vals):
        s+=f'<rect x="{x+i*bw+6:.0f}" y="{y+88-v}" width="{bw-12:.0f}" height="{v}" rx="3" fill="currentColor" opacity=".45"/>'+tx(x+i*bw+bw/2,y+104,str(v),11)
    return s
def fig2(t):
    if t:
        s=bars(40,20,S1,'Steady, in ms',280)+bars(40,160,S2,'Jumpy, in ms',280)+mt(180,292,['Both average about 31 ms.','Only the second has high jitter.'],12)
        return mk('360 336',DEFS+s,L2,True)
    s=bars(24,24,S1,'Steady, in ms',270)+bars(346,24,S2,'Jumpy, in ms',270)+mt(320,160,['Both average about 31 ms.','Only the second has high jitter.'],12)
    return mk('640 200',DEFS+s,L2)
C3=[['Latency','how long'],['Ping','one way to time it'],['Jitter','how much it varies'],['Loss','what never arrives']]
C4=[['Wi-Fi','signal and crowding'],['Router','queues when busy'],['Provider','its routing'],['Distance','to the server']]
def boxes(C,label,note,flow,t,acc):
    s=DEFS
    if t:
        step=102 if flow else 82
        for i,c in enumerate(C):
            y=8+i*step; s+=rb(50,y,260,74,c,acc=(i==acc),sz=12.5)
            if flow and i<3: s+=ln(180,y+74,180,y+step)
        y=8+4*step; return mk(f'360 {y+44}',s+mt(180,y+12,note,12),label,True)
    for i,c in enumerate(C):
        x=8+i*162; s+=rb(x,16,138,70,c,acc=(i==acc),sz=11)
        if flow and i<3: s+=ln(x+138,51,x+162,51)
    return mk('640 158',s+mt(320,122,note,12),label)
N3=['A download speed figure','tells you none of these.']; N4=['Each stage can add','delay of its own.']
WIDE=(fig1(False),fig2(False),boxes(C3,L3,N3,False,False,0),boxes(C4,L4,N4,True,False,0))
TALL=(fig1(True),fig2(True),boxes(C3,L3,N3,False,True,0),boxes(C4,L4,N4,True,True,0))

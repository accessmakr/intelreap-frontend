"""Four diagrams for 'What Is a Good Internet Speed?'. Wide and tall drawn separately, same words in both. Page order:
1 activities add up against a plan (section 03); 2 download, upload and latency do different jobs (04);
3 where speed is lost on the way to your device (05); 4 is my speed enough, a decision flow (05)."""
from svgkit import *
from dns_figs import rb,mt,mk
# ---- 1 activities add up
ACT=[('4K video',20),('1080p video',5),('HD video call',3.8),('Online game',4),('Browsing',1)]
TOT=sum(v for _,v in ACT); PLAN=100; SPARE=round(PLAN-TOT,1)
def f(v): return ('%g'%v)
L1=f'An example household adds up its activities: 4K video 20 Mbps, 1080p video 5, an HD video call 3.8, an online game 4 and browsing 1 make {f(TOT)} Mbps at once; against an example plan of {PLAN} Mbps that leaves {f(SPARE)} Mbps spare'
def add_wide():
    s=DEFS
    for i,(n,v) in enumerate(ACT):
        x=2+i*128; s+=rb(x,8,112,46,[n,f(v)+' Mbps'],sz=11)
        if i<4: s+=tx(x+120,36,'+',15)
    for i in range(5): s+=ln(2+i*128+56,54,2+i*128+56,64,arrow=False)
    s+=ln(58,64,570,64,arrow=False)+ln(320,64,170,100)+ln(320,64,470,100)
    s+=rb(40,100,260,46,['Everything at once',f(TOT)+' Mbps'],sz=12)+rb(340,100,260,46,['Example plan',f(PLAN)+' Mbps'],sz=12)
    s+=ln(170,146,260,176)+ln(470,146,380,176)
    s+=rb(200,176,240,50,['Spare capacity',f'{f(PLAN)} minus {f(TOT)} = {f(SPARE)} Mbps'],acc=True,sz=12)
    s+=tx(320,252,'Example household. Figures from YouTube, Netflix, Zoom and the FCC.',11.5)
    return mk('640 268',s,L1)
def add_tall():
    s=DEFS; y=8
    for i,(n,v) in enumerate(ACT):
        s+=rb(60,y,240,42,[n,f(v)+' Mbps'],sz=12); y+=42
        if i<4: s+=tx(180,y+13,'+',14); y+=18
    y+=12; s+=ln(180,y,180,y+16); y+=16
    tm=y+23; s+=rb(60,y,240,46,['Everything at once',f(TOT)+' Mbps'],sz=12); y+=46+14
    s+=rb(60,y,240,46,['Example plan',f(PLAN)+' Mbps'],sz=12); y+=46
    s+=ln(180,y,180,y+16); y+=16
    sm=y+28; s+=rb(60,y,240,56,['Spare capacity',f'{f(PLAN)} minus {f(TOT)} = {f(SPARE)} Mbps'],acc=True,sz=12); y+=56
    s+=ln(60,tm,30,tm,arrow=False)+ln(30,tm,30,sm,arrow=False)+ln(30,sm,60,sm)
    s+=mt(180,y+22,['Example household. Figures from','YouTube, Netflix, Zoom and the FCC.'],11.5)
    return mk('360 %d'%(y+50),s,L1,True)
# ---- 2 three jobs
L2='Your connection has three numbers: download is data coming to you and is measured in Mbps, upload is data going out and is measured in Mbps, and latency is the time for a message to reach a server and come back and is measured in milliseconds'
TJ=[('Download',['Data coming to you','Measured in Mbps']),('Upload',['Data going out','Measured in Mbps']),('Latency',['Time to a server and back','Measured in milliseconds'])]
def jobs_wide():
    s=DEFS+tx(320,18,'Your connection has three numbers',12.5)
    for i,(n,c) in enumerate(TJ): s+=rb(6+i*212,32,204,70,[n]+c,acc=(i==2),sz=11.5)
    return mk('640 118',s,L2)
def jobs_tall():
    s=DEFS+tx(180,18,'Your connection has three numbers',12.5); y=32
    for i,(n,c) in enumerate(TJ): s+=rb(30,y,300,72,[n]+c,acc=(i==2),sz=12); y+=82
    return mk('360 %d'%(y+4),s,L2,True)
# ---- 3 where speed is lost
L3='Where speed can be lost on the way to your device: your ISP, the modem or terminal, your router, then Wi-Fi or an Ethernet cable, then the device; testing with a cable plugged into the router leaves Wi-Fi and the device out of the result'
CH=[['Your ISP'],['Modem or','terminal'],['Router'],['Wi-Fi or','Ethernet cable'],['Your device']]
def chain_wide():
    s=DEFS
    for i,c in enumerate(CH):
        x=2+i*130; s+=rb(x,10,116,50,c,acc=(i==2),sz=11.5)
        if i<4: s+=ln(x+116,35,x+130,35)
    s+=ln(320,122,320,60,dash=True)+rb(190,122,260,50,['Test here with a cable','from the router to a laptop'],sz=11.5)
    s+=tx(320,204,'Wi-Fi sharing and device limits come after the router.',12)
    return mk('640 220',s,L3)
def chain_tall():
    s=DEFS; y=8; ry=0
    for i,c in enumerate(CH):
        if i==2: ry=y
        s+=rb(14,y,170,46,[' '.join(c)],acc=(i==2),sz=12); y+=46
        if i<4: s+=ln(99,y,99,y+14); y+=18
    s+=rb(196,ry+96,150,62,['Test here with a cable','from the router to a laptop'],sz=11)
    s+=ln(250,ry+96,184,ry+23,dash=True)
    s+=mt(180,y+26,['Wi-Fi sharing and device limits','come after the router.'],12)
    return mk('360 %d'%(y+56),s,L3,True)
# ---- 4 is my speed enough
L4='Is my speed enough: run a wired speed test; if it is far below your plan, contact your ISP; if not, run the same test on Wi-Fi; if Wi-Fi is much lower than wired, Wi-Fi or the device limits it; if not, compare the result with your need, and if your need is above the result you need more speed or fewer uses at once, otherwise you have enough'
def flow_wide():
    s=DEFS+rb(210,6,220,34,['Run a wired speed test'],sz=11.5)+ln(320,40,320,58)
    s+=rb(210,58,220,34,['Far below your plan?'],sz=11.5)+ln(250,92,150,118)+tx(168,104,'Yes',11.5)+ln(390,92,500,118)+tx(474,104,'No',11.5)
    s+=rb(20,118,200,40,['Contact your ISP'],acc=True,sz=11.5)+rb(420,118,200,40,['Run the same test','on Wi-Fi'],sz=11)
    s+=ln(520,158,520,176)+rb(420,176,200,34,['Much lower than wired?'],sz=11)
    s+=ln(470,210,340,234)+tx(386,216,'Yes',11.5)+ln(570,210,545,234)+tx(574,224,'No',11.5)
    s+=rb(210,234,200,40,['Wi-Fi or device','limits it'],acc=True,sz=11)+rb(440,234,180,40,['Compare with','your need'],sz=11)
    s+=ln(500,274,360,298)+ln(570,274,560,298)
    s+=rb(250,298,220,48,['Need above your result:','more speed or','fewer uses at once'],sz=10.5)
    s+=rb(480,298,150,48,['Need below your','result: you have','enough'],acc=True,sz=10.5)
    return mk('640 354',s,L4)
def flow_tall():
    s=DEFS+rb(90,6,180,34,['Run a wired speed test'],sz=11.5)+ln(180,40,180,56)
    s+=rb(90,56,180,34,['Far below your plan?'],sz=11.5)+ln(130,90,95,116)+tx(86,106,'Yes',11.5)+ln(230,90,265,116)+tx(296,104,'No',11.5)
    s+=rb(10,116,160,40,['Contact your ISP'],acc=True,sz=11.5)+rb(190,116,160,40,['Run the same test','on Wi-Fi'],sz=11)
    s+=ln(270,156,270,176)+rb(190,176,160,34,['Much lower than wired?'],sz=10.5)
    s+=ln(230,210,100,234)+tx(132,216,'Yes',11.5)+ln(300,210,285,234)+tx(322,224,'No',11.5)
    s+=rb(10,234,160,40,['Wi-Fi or device','limits it'],acc=True,sz=11)+rb(190,234,160,40,['Compare with','your need'],sz=11)
    s+=ln(240,274,95,300)+ln(290,274,270,300)
    s+=rb(10,300,170,56,['Need above your result:','more speed or','fewer uses at once'],sz=10.5)
    s+=rb(190,300,160,56,['Need below your','result: you have','enough'],acc=True,sz=10.5)
    return mk('360 372',s,L4,True)
WIDE=[add_wide(),jobs_wide(),chain_wide(),flow_wide()]
TALL=[add_tall(),jobs_tall(),chain_tall(),flow_tall()]

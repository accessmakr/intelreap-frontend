"""Five diagrams for 'Why Does My Internet Speed Fluctuate?'. Wide (desktop) and tall (phone) are drawn separately for the same concept.
Page order = drawing order here: 1 where each cause sits on the path; 2 illustrative evening dip; 3 idle vs loaded delay; 4 why speed tests differ; 5 isolation order."""
from svgkit import *
from dns_figs import rb,mt,mk
A='var(--color-accent-primary,#0ea5e9)'
# ---- 1 where each cause sits on the path
L1='Your connection is a chain from device to provider, and each link has its own common causes of speed changes'
P1=[('Device',['Background updates','Too many devices'],False),('Wi-Fi',['Interference','Weak signal'],False),('Router',['Weak processor','Old firmware'],False),('Modem',['Old DOCSIS version','Line signal errors'],False),('Provider',['Shared capacity','Peak-hour load'],True)]
def path_wide():
    s=DEFS
    for i,(n,c,acc) in enumerate(P1):
        x=8+i*126; s+=rb(x,10,112,44,[n],acc=acc,sz=13)
        if i<4: s+=ln(x+112,32,x+126,32)
        s+=mt(x+56,80,c,11,'middle',0.85)
    s+=f'<line x1="8" y1="128" x2="498" y2="128" stroke="currentColor" stroke-opacity="0.4"/><line x1="512" y1="128" x2="624" y2="128" stroke="{A}" stroke-opacity="0.8"/>'
    s+=tx(253,148,'Inside your home: you can test and fix these',12)+tx(568,148,'Provider side',12)
    return mk('640 160',s,L1)
def path_tall():
    s=DEFS; y=8
    for i,(n,c,acc) in enumerate(P1):
        s+=rb(20,y,320,60,[n,c[0]+' · '+c[1]],acc=acc,sz=13)
        y+=60
        if i<4: s+=ln(180,y,180,y+16); y+=20
    s+=mt(180,y+26,['The first four links are inside your home','and can be tested. The last is the provider.'],12.5)
    return mk('360 %d'%(y+66),s,L1,True)
# ---- 2 illustrative evening dip
L2='Illustrative shape only, not measured data: on a congested line, speed can be highest overnight and lowest in the busy evening window'
PTS=[(0,90),(3,95),(6,92),(9,90),(12,88),(15,86),(18,80),(19,62),(21,48),(23,60),(24,85)]
def curve(x0,k,ytop,hh):
    return ' '.join(f'{x0+h*k:.1f},{ytop+hh-(v/100)*hh:.1f}' for h,v in PTS)
def eve_wide():
    x0,k,yt,hh=50,23.3,24,150
    s=f'<rect x="{x0+19*k:.1f}" y="{yt}" width="{4*k:.1f}" height="{hh}" fill="{A}" fill-opacity="0.14"/>'
    s+=f'<line x1="{x0}" y1="{yt+hh}" x2="{x0+24*k:.1f}" y2="{yt+hh}" stroke="currentColor" stroke-opacity="0.45"/><line x1="{x0}" y1="{yt}" x2="{x0}" y2="{yt+hh}" stroke="currentColor" stroke-opacity="0.45"/>'
    s+=f'<polyline points="{curve(x0,k,yt,hh)}" fill="none" stroke="{A}" stroke-width="2.4" stroke-linejoin="round"/>'
    for h,t in ((0,'12 am'),(6,'6 am'),(12,'12 pm'),(18,'6 pm'),(24,'12 am')): s+=tx(x0+h*k,yt+hh+18,t,11)
    s+=tx(x0+21*k,yt-8,'Weekdays 7 to 11 pm local time',11,'middle',0.9,700)+tx(14,yt+hh/2,'Speed',11,'middle',0.75).replace('<text ','<text transform="rotate(-90 14 %d)" '%(yt+hh/2),1)
    s+=tx(330,222,'The shaded window is the evening period the FCC uses for its broadband reports.',12)
    return mk('640 236',s,L2)
def eve_tall():
    x0,k,yt,hh=40,11.7,24,150
    s=f'<rect x="{x0+19*k:.1f}" y="{yt}" width="{4*k:.1f}" height="{hh}" fill="{A}" fill-opacity="0.14"/>'
    s+=f'<line x1="{x0}" y1="{yt+hh}" x2="{x0+24*k:.1f}" y2="{yt+hh}" stroke="currentColor" stroke-opacity="0.45"/><line x1="{x0}" y1="{yt}" x2="{x0}" y2="{yt+hh}" stroke="currentColor" stroke-opacity="0.45"/>'
    s+=f'<polyline points="{curve(x0,k,yt,hh)}" fill="none" stroke="{A}" stroke-width="2.6" stroke-linejoin="round"/>'
    for h,t in ((0,'12 am'),(6,'6 am'),(12,'12 pm'),(18,'6 pm'),(24,'12 am')): s+=tx(x0+h*k,yt+hh+18,t,11.5)
    s+=mt(x0+21*k-40,yt-10,['7 to 11 pm'],11.5,'middle',0.95,700)
    s+=mt(180,224,['The shaded window is the evening','period the FCC uses for its reports.','The curve is an illustration, not data.'],12.5)
    return mk('360 290',s,L2,True)
# ---- 3 idle vs loaded delay
L3='Bufferbloat: when a link is busy its buffer fills and every packet waits in line, so delay rises even though the speed number does not change'
def load_wide():
    s=tx(14,22,'Delay a request experiences (illustrative, not measured)',12,'start',0.85,700)
    s+=rb(14,36,70,40,['Idle'],sz=12)+f'<rect x="96" y="46" width="60" height="20" rx="5" fill="currentColor" fill-opacity="0.18" stroke="currentColor" stroke-opacity="0.4"/>'+tx(168,61,'Packets pass at once',12,'start')
    s+=rb(14,96,70,40,['Busy'],acc=True,sz=12)+f'<rect x="96" y="106" width="360" height="20" rx="5" fill="{A}" fill-opacity="0.35" stroke="{A}"/>'+tx(468,121,'Packets wait in a full buffer',12,'start')
    s+=tx(320,170,'The queue grows, so delay grows, while the plan speed stays the same.',12)
    return mk('640 184',s,L3)
def load_tall():
    s=tx(14,20,'Delay a request experiences',13,'start',0.9,700)+tx(14,38,'(illustrative, not measured)',12,'start',0.8)
    s+=rb(14,54,70,40,['Idle'],sz=12.5)+f'<rect x="96" y="64" width="50" height="20" rx="5" fill="currentColor" fill-opacity="0.18" stroke="currentColor" stroke-opacity="0.4"/>'+tx(96,112,'Packets pass at once',12.5,'start')
    s+=rb(14,130,70,40,['Busy'],acc=True,sz=12.5)+f'<rect x="96" y="140" width="244" height="20" rx="5" fill="{A}" fill-opacity="0.35" stroke="{A}"/>'+tx(96,188,'Packets wait in a full buffer',12.5,'start')
    s+=mt(180,222,['The queue grows, so delay grows,','while the plan speed stays the same.'],12.5)
    return mk('360 256',s,L3,True)
# ---- 4 why speed tests differ
L4='A speed test measures the whole path to one test server, so the server you use and the load on it change the number on the same line'
def test_wide():
    B=[('Your device',['Wi-Fi, other devices'],False),('Home network',['router and modem'],False),('Provider',['shared capacity'],False),('Test server',['distance and load'],True)]
    s=DEFS
    for i,(n,c,acc) in enumerate(B):
        x=8+i*160; s+=rb(x,12,136,56,[n]+c,acc=acc,sz=12)
        if i<3: s+=ln(x+136,40,x+160,40)
    s+=f'<path d="M20 86 H 612" stroke="currentColor" stroke-opacity="0.4" fill="none"/>'+tx(316,108,'The result covers this whole path, and any link can change it',12)
    s+=tx(316,140,'A different server or a different hour gives a different number on the same line.',12,'middle',0.9,700)
    return mk('640 152',s,L4)
def test_tall():
    B=[('Your device',['Wi-Fi, other devices'],False),('Home network',['router and modem'],False),('Provider',['shared capacity'],False),('Test server',['distance and load'],True)]
    s=DEFS; y=8
    for i,(n,c,acc) in enumerate(B):
        s+=rb(20,y,320,56,[n]+c,acc=acc,sz=13); y+=56
        if i<3: s+=ln(180,y,180,y+16); y+=20
    s+=mt(180,y+26,['The result covers this whole path.','A different server or hour gives a','different number on the same line.'],12.5)
    return mk('360 %d'%(y+92),s,L4,True)
# ---- 5 isolation order
L5='Diagnosis order: test wired first, then time of day, then your own devices, then the modem, then the stability check, and only then call the provider'
S5=[('1 Wired test',['Wired steady,','Wi-Fi not:','fix the Wi-Fi']),('2 Time of day',['Only evenings:','congestion']),('3 Your devices',['Better with extras','paused: your side']),('4 Modem',['Errors in log:','line problem']),('5 Stability check',['Delay spikes:','evidence for ISP'])]
def iso_wide():
    s=DEFS
    for i,(n,c) in enumerate(S5):
        x=8+i*126; s+=rb(x,10,112,44,[n],acc=(i==4),sz=11.5)
        if i<4: s+=ln(x+112,32,x+126,32)
        s+=mt(x+56,80,c,11,'middle',0.85)
    s+=tx(320,148,'Each step rules out one layer, so the one that still fails is the one to fix or report.',12)
    return mk('640 162',s,L5)
def iso_tall():
    s=DEFS; y=8
    for i,(n,c) in enumerate(S5):
        s+=rb(20,y,320,64,[n,' '.join(c)],acc=(i==4),sz=13); y+=64
        if i<4: s+=ln(180,y,180,y+16); y+=20
    s+=mt(180,y+26,['Each step rules out one layer.'],12.5)
    return mk('360 %d'%(y+46),s,L5,True)
WIDE=[path_wide(),eve_wide(),load_wide(),test_wide(),iso_wide()]
TALL=[path_tall(),eve_tall(),load_tall(),test_tall(),iso_tall()]

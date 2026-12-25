"""Four diagrams for 'Is 300 Mbps Fast?'. Wide and tall drawn separately, same words in both. Page order:
1 Mbps to megabytes per second (section 01); 2 an example household against each speed tier (02);
3 how to read a plan name such as 300/20 (03); 4 plan speed is not device speed over Wi-Fi (04)."""
from svgkit import *
from dns_figs import rb,mt,mk,A
def bar(x,y,w,h,acc=False):
    return f'<rect x="{x}" y="{y}" width="{max(w,0):.1f}" height="{h}" rx="5" fill="{A if acc else "currentColor"}" fill-opacity="{0.55 if acc else 0.06}" stroke="{A if acc else "currentColor"}" stroke-opacity="{0.9 if acc else 0.35}"/>'
# ---- 1 Mbps to MB/s
L1='Converting a plan speed to file speed: 300 Mbps is megabits per second; divide by 8 to get 37.5 MB/s, megabytes per second at best; a 100 GB file divided by that speed takes about 44 minutes'
def conv_wide():
    s=DEFS+rb(10,24,150,64,['300 Mbps','megabits per second'],sz=12)+ln(160,56,260,56)+tx(210,46,'÷ 8',12.5)
    s+=rb(260,24,150,64,['37.5 MB/s','megabytes per second','at best'],acc=True,sz=12)+ln(410,56,490,56)+tx(450,46,'file ÷ speed',11.5)
    s+=rb(490,24,140,64,['A 100 GB file','about 44 minutes'],sz=12)
    s+=tx(320,126,'Maximum figures. Overhead and server limits are ignored.',12)
    return mk('640 142',s,L1)
def conv_tall():
    s=DEFS+rb(60,8,240,56,['300 Mbps','megabits per second'],sz=12.5)+ln(180,64,180,92)+tx(206,84,'÷ 8',12.5,'start')
    s+=rb(60,92,240,64,['37.5 MB/s','megabytes per second','at best'],acc=True,sz=12.5)+ln(180,156,180,184)+tx(206,176,'file ÷ speed',12.5,'start')
    s+=rb(60,184,240,56,['A 100 GB file','about 44 minutes'],sz=12.5)
    s+=mt(180,268,['Maximum figures. Overhead and','server limits are ignored.'],12)
    return mk('360 296',s,L1,True)
# ---- 2 example household against tiers
HH=33.8; TIERS=[50,100,150,300,500,1000]
def pct(t): return int(HH/t*100+0.5)
L2='An example household that uses 33.8 Mbps at once, against each speed: it uses '+', '.join(f'{pct(t)} percent of {t:,} Mbps' for t in TIERS)
def tiers_wide():
    s=DEFS+tx(320,16,'Share of each speed the example household uses at once (33.8 Mbps)',12.5)
    for i,t in enumerate(TIERS):
        y=30+i*36; s+=tx(96,y+19,f'{t:,} Mbps',12,'end',0.9)+bar(110,y,420,26)+bar(110,y,420*HH/t,26,True)+tx(540,y+19,f'{pct(t)} percent',12,'start',0.9)
    return mk('640 252',s,L2)
def tiers_tall():
    s=DEFS+mt(180,16,['Share of each speed the example','household uses at once (33.8 Mbps)'],12.5)
    for i,t in enumerate(TIERS):
        y=50+i*40; s+=tx(76,y+19,f'{t:,} Mbps',11.5,'end',0.9)+bar(86,y,190,26)+bar(86,y,190*HH/t,26,True)+tx(284,y+19,f'{pct(t)} percent',11.5,'start',0.9)
    return mk('360 296',s,L2,True)
# ---- 3 reading a plan name
L3='How to read a plan name: in 300/20 Mbps the first number is the download speed, 300 Mbps, and the second is the upload speed, 20 Mbps; 50/50 Mbps means 50 down and 50 up'
def read_wide():
    s=DEFS+rb(230,8,180,44,['300/20 Mbps'],sz=13)+ln(280,52,170,84)+ln(360,52,470,84)
    s+=rb(40,84,260,60,['First number: 300 Mbps','Download','Data coming to you'],acc=True,sz=12)+rb(340,84,260,60,['Second number: 20 Mbps','Upload','Data going out'],sz=12)
    s+=tx(320,178,'50/50 Mbps means 50 down and 50 up.',12.5)
    return mk('640 196',s,L3)
def read_tall():
    s=DEFS+rb(90,8,180,44,['300/20 Mbps'],sz=13)+ln(180,52,180,72)
    s+=rb(20,72,300,66,['First number: 300 Mbps','Download','Data coming to you'],acc=True,sz=12)+rb(20,158,300,66,['Second number: 20 Mbps','Upload','Data going out'],sz=12)
    s+=ln(270,30,340,30,arrow=False)+ln(340,30,340,191,arrow=False)+ln(340,191,320,191)
    s+=mt(180,254,['50/50 Mbps means','50 down and 50 up.'],12.5)
    return mk('360 290',s,L3,True)
# ---- 4 plan speed is not device speed
L4='Plan speed is not device speed: a 300 Mbps plan reaches your router, Wi-Fi is shared by every device, and your device has its own top Wi-Fi rate, so the result is limited by the narrowest step; for example a one-stream Wi-Fi 4 device has a top rate of 150 Mbps and real speed is typically 75 percent or less of that, about 112 Mbps'
W4=[['Your plan','300 Mbps'],['Router Wi-Fi','shared by every device'],['Your device','its own top Wi-Fi rate'],['What you get','limited by the','narrowest step']]
EX=['Example: a one-stream Wi-Fi 4 device has a top rate of 150 Mbps.','Real speed is typically 75 percent or less of that, about 112 Mbps.']
def wifi_wide():
    s=DEFS
    for i,c in enumerate(W4):
        x=4+i*162; s+=rb(x,10,144,58,c,acc=(i==3),sz=11.5)
        if i<3: s+=ln(x+144,39,x+162,39)
    s+=ln(404,68,404,100,dash=True)+rb(90,100,430,56,EX,sz=11.5)
    s+=tx(320,186,'Illustration. Figures from TP-Link, citing the Wi-Fi Alliance.',12)
    return mk('640 202',s,L4)
def wifi_tall():
    s=DEFS; y=8; dm=0
    for i,c in enumerate(W4):
        if i==2: dm=y+27
        s+=rb(20,y,280,54,c,acc=(i==3),sz=12); y+=54
        if i<3: s+=ln(160,y,160,y+14); y+=18
    y+=18; em=y+33
    s+=rb(20,y,296,66,['Example: a one-stream Wi-Fi 4','device has a top rate of 150 Mbps.','Real speed is typically 75 percent or','less of that, about 112 Mbps.'],sz=11); y+=66
    s+=ln(300,dm,338,dm,dash=True,arrow=False)+ln(338,dm,338,em,dash=True,arrow=False)+ln(338,em,316,em,dash=True)
    s+=mt(180,y+24,['Illustration. Figures from TP-Link,','citing the Wi-Fi Alliance.'],12)
    return mk('360 %d'%(y+54),s,L4,True)
WIDE=[conv_wide(),tiers_wide(),read_wide(),wifi_wide()]
TALL=[conv_tall(),tiers_tall(),read_tall(),wifi_tall()]

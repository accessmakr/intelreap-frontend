"""Four diagrams for 'What Is Device Fingerprinting?'. Wide and tall drawn separately for the same concept.
Page order: 1 how a script builds and uses a fingerprint (survey s1.1, s3.2); 2 identifying bits per signal (survey Table 3, AmIUnique 2016);
3 cookie vs fingerprint (survey s1.1, s3.2 FP-Stalker); 4 three defence strategies (survey s4, Mozilla)."""
from svgkit import *
from dns_figs import rb,mt,mk
A='var(--color-accent-primary,#0ea5e9)'
# ---- 1 how it works
L1='A page script reads device details from browser interfaces, combines them into one value, and the server recognises that value on the next visit'
S1=[('1 Load',['A page includes','a script']),('2 Read',['Screen, time zone,','canvas, WebGL']),('3 Combine',['Values joined','into one record']),('4 Hash',['Record becomes','one short ID']),('5 Match',['Same ID on a','later visit'])]
def how_wide():
    s=DEFS
    for i,(n,c) in enumerate(S1):
        x=8+i*126; s+=rb(x,10,112,44,[n],acc=(i==3),sz=11.5)
        if i<4: s+=ln(x+112,32,x+126,32)
        s+=mt(x+56,80,c,11,'middle',0.85)
    s+=tx(320,148,'Nothing is stored in the browser: the ID is recomputed from the device each time.',12)
    return mk('640 162',s,L1)
def how_tall():
    s=DEFS; y=8
    for i,(n,c) in enumerate(S1):
        s+=rb(20,y,320,60,[n,' '.join(c)],acc=(i==3),sz=13); y+=60
        if i<4: s+=ln(180,y,180,y+16); y+=20
    s+=mt(180,y+26,['Nothing is stored in the browser:','the ID is recomputed each time.'],12.5)
    return mk('360 %d'%(y+60),s,L1,True)
# ---- 2 identifying bits per signal (AmIUnique 2016, Table 3)
L2='Identifying information per signal in the 2016 AmIUnique study: user agent and canvas carry the most, but the bits are not simply added because signals overlap'
B2=[('User agent',9.779),('Canvas',8.278),('Content language',5.918),('Screen and colour depth',4.889),('WebGL renderer',3.406),('Time zone',3.338),('Platform',2.310)]
def bits_wide():
    s=''
    for i,(n,v) in enumerate(B2):
        y=14+i*26; s+=tx(8,y+13,n,12,'start',0.9)+f'<rect x="200" y="{y}" width="{v*36:.1f}" height="18" rx="4" fill="{A}" fill-opacity="0.45" stroke="{A}"/>'+tx(200+v*36+8,y+13,f'{v:.1f} bits',12,'start',0.9,700)
    s+=tx(320,214,'One bit halves the number of devices that match. Figures describe that study\'s visitors, not you.',11.5)
    return mk('640 228',s,L2)
def bits_tall():
    s=''
    for i,(n,v) in enumerate(B2):
        y=14+i*44; s+=tx(10,y+8,n,12.5,'start',0.9)+f'<rect x="10" y="{y+14}" width="{v*28:.1f}" height="16" rx="4" fill="{A}" fill-opacity="0.45" stroke="{A}"/>'+tx(10+v*28+8,y+27,f'{v:.1f} bits',12,'start',0.9,700)
    s+=mt(180,14+7*44+10,['One bit halves the devices that match.','Figures describe that study\'s visitors.'],12)
    return mk('360 %d'%(14+7*44+56),s,L2,True)
# ---- 3 cookie vs fingerprint
L3='A cookie is an ID stored in the browser and lost when it is cleared; a fingerprint is computed from the device and changes only when the device does'
def cmp_wide():
    s=DEFS+tx(160,16,'Cookie',13,'middle',0.95,700)+tx(480,16,'Fingerprint',13,'middle',0.95,700)
    for i,(a,b) in enumerate((('ID is stored in the browser','Nothing is stored'),('Clearing cookies deletes it','Survives clearing cookies'),('Does not change','Shifts when the device or browser updates'))):
        y=28+i*58; s+=rb(8,y,300,44,[a],sz=12)+rb(332,y,300,44,[b],acc=True,sz=12)
    s+=tx(320,216,'A study found 45.5% of fingerprints had changed after one day, so matching has to tolerate change.',11.5)
    return mk('640 232',s,L3)
def cmp_tall():
    s=DEFS+tx(180,16,'Cookie',13,'middle',0.95,700); y=26
    for a in ('ID is stored in the browser','Clearing cookies deletes it','Does not change'): s+=rb(30,y,300,38,[a],sz=12.5); y+=46
    y+=10; s+=tx(180,y+6,'Fingerprint',13,'middle',0.95,700); y+=16
    for b in ('Nothing is stored','Survives clearing cookies','Shifts when the device updates'): s+=rb(30,y,300,38,[b],acc=True,sz=12.5); y+=46
    s+=mt(180,y+22,['45.5% of fingerprints had changed','after one day in one study.'],12)
    return mk('360 %d'%(y+56),s,L3,True)
# ---- 4 defences
L4='Defences work by blocking the scripts, adding noise to the readings, or making many browsers look the same; each has limits'
D4=[('Block the scripts',['Filter lists stop known','fingerprinting scripts']),('Add noise',['Randomise canvas and','similar readings']),('Look the same',['Many browsers report','one common profile'])]
def def_wide():
    s=DEFS
    for i,(n,c) in enumerate(D4):
        x=8+i*211; s+=rb(x,10,190,44,[n],acc=(i==1),sz=12.5)+mt(x+95,80,c,11.5,'middle',0.85)
    s+=tx(320,150,'Limit: unusual settings can make a browser stand out, and unknown scripts are not on any list.',12)
    return mk('640 168',s,L4)
def def_tall():
    s=DEFS; y=8
    for i,(n,c) in enumerate(D4):
        s+=rb(20,y,320,60,[n,' '.join(c)],acc=(i==1),sz=12.5); y+=60+12
    s+=mt(180,y+16,['Limit: unusual settings can make a','browser stand out, and unknown scripts','are not on any list.'],12)
    return mk('360 %d'%(y+66),s,L4,True)
WIDE=[how_wide(),bits_wide(),cmp_wide(),def_wide()]
TALL=[how_tall(),bits_tall(),cmp_tall(),def_tall()]

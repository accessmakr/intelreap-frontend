"""Four diagrams for 'GPU Troubleshooting'. Wide and tall drawn separately, same words in both. Page order:
1 symptom to first check (page section 01); 2 the order to rule out causes (02); 3 display driver timeout and recovery (03, Microsoft); 4 GPU-bound or not (04)."""
from svgkit import *
from dns_figs import rb,mt,mk
# ---- 1 symptom -> first check
L1='Five common symptoms and the first check for each: a driver that stopped responding, a black screen, high usage at idle, low usage with a low frame rate, and glitches or crashes'
SYM=[(['Driver stopped','responding'],['Update or roll','back the driver']),
     (['Black or','blank screen'],['Cable and input,','then Win+Ctrl+','Shift+B']),
     (['High usage','at idle'],['Task Manager:','which process','is it?']),
     (['Low usage,','low frame rate'],['Is the CPU or','a frame cap','the limit?']),
     (['Glitches or','crashes'],['Cable, driver,','then heat, power,','seating'])]
def sym_wide():
    s=DEFS+rb(220,6,200,32,['What do you see?'],sz=12.5)
    for i,(a,b) in enumerate(SYM):
        x=6+i*126
        s+=ln(320,38,x+59,66)+rb(x,66,118,48,a,sz=11)+ln(x+59,114,x+59,134)+rb(x,134,118,64,b,acc=True,sz=10.5)
    s+=tx(320,226,'Start with the symptom, then follow the order in section 02.',12)
    return mk('640 242',s,L1)
def sym_tall():
    s=DEFS+tx(180,18,'What do you see? Start with the symptom.',12.5,'middle',0.9); y=34
    for a,b in SYM:
        s+=rb(10,y,148,56,a,sz=12)+ln(158,y+28,198,y+28)+rb(198,y,152,56,b,acc=True,sz=11); y+=68
    s+=mt(180,y+14,['Then follow the order in section 02.'],12)
    return mk('360 %d'%(y+34),s,L1,True)
# ---- 2 order of checks
L2='Rule out causes in order: the display path, a driver reset, the driver, heat and power, seating, then a cross-test in another system'
O2=[('1 Display',['Monitor, cable,','input source']),('2 Reset',['Win+Ctrl+','Shift+B']),('3 Driver',['Update, roll','back, reinstall']),('4 Heat, power',['Temperatures,','dust, supply']),('5 Seating',['Reseat card and','power plugs']),('6 Cross-test',['Other PC or','known-good card'])]
def ord_wide():
    s=DEFS
    for i,(n,c) in enumerate(O2):
        x=4+i*106; s+=rb(x,10,98,44,[n],acc=(i==5),sz=11)
        if i<5: s+=ln(x+98,32,x+106,32)
        s+=mt(x+49,80,c,10.5,'middle',0.85)
    s+=tx(320,138,'Go in order and stop at the first step that fixes it.',12)
    return mk('640 152',s,L2)
def ord_tall():
    s=DEFS; y=8
    for i,(n,c) in enumerate(O2):
        s+=rb(20,y,320,56,[n,('' if c[0].endswith('+') else ' ').join(c)],acc=(i==5),sz=12.5); y+=56
        if i<5: s+=ln(180,y,180,y+14); y+=18
    s+=mt(180,y+22,['Go in order and stop at the first','step that fixes it.'],12.5)
    return mk('360 %d'%(y+56),s,L2,True)
# ---- 3 timeout detection and recovery (Microsoft)
L3='Timeout detection and recovery: an app sends work, the GPU takes longer than two seconds, Windows resets the display driver, the screen flickers and the desktop returns; if it repeats, five or more hangs in one minute end in a stop error'
T3=[['App sends work','to the GPU'],['GPU takes longer','than 2 seconds'],['Windows resets','the display driver'],['Screen flickers,','desktop returns']]
STOP=['If it repeats: five or more','hangs in one minute: stop error']
def tdr_wide():
    s=DEFS
    for i,c in enumerate(T3):
        x=6+i*158; s+=rb(x,10,148,56,c,acc=(i==2),sz=11.5)
        if i<3: s+=ln(x+148,38,x+158,38)
    s+=ln(396,66,396,100,dash=True)+rb(266,100,260,52,STOP,sz=11.5)
    s+=tx(320,182,'Default timeout: two seconds. Source: Microsoft.',12)
    return mk('640 198',s,L3)
def tdr_tall():
    s=DEFS; y=8; y3=0
    for i,c in enumerate(T3):
        if i==2: y3=y
        s+=rb(14,y,300,56,[' '.join(c)] if len(' '.join(c))<26 else [c[0]+' '+c[1]],acc=(i==2),sz=12); y+=56
        if i<3: s+=ln(164,y,164,y+14); y+=18
    y+=22; ys=y
    s+=ln(314,y3+28,334,y3+28,dash=True,arrow=False)+ln(334,y3+28,334,ys+28,dash=True,arrow=False)+ln(334,ys+28,314,ys+28,dash=True)
    s+=rb(14,ys,300,56,STOP,sz=12); y=ys+56
    s+=mt(180,y+22,['Default timeout: two seconds.','Source: Microsoft.'],12.5)
    return mk('360 %d'%(y+56),s,L3,True)
# ---- 4 GPU-bound or not
L4='Watch GPU usage while the game runs: high usage with a low frame rate means the GPU is the limit; low usage with a low frame rate means something else limits it, such as the CPU, a frame cap or the wrong GPU'
def bound_wide():
    s=DEFS+rb(120,6,400,48,['Play the game and watch GPU usage','in Task Manager, Performance, GPU'],sz=12)
    s+=ln(250,54,160,86)+ln(390,54,480,86)
    s+=rb(20,86,280,44,['High usage, low frame rate'],sz=12)+ln(160,130,160,150)+rb(20,150,280,66,['The GPU is the limit','Lower the resolution or graphics settings'],acc=True,sz=11.5)
    s+=rb(340,86,280,44,['Low usage, low frame rate'],sz=12)+ln(480,130,480,150)+rb(340,150,280,66,['Something else is the limit','The CPU, a frame cap or the wrong GPU'],acc=True,sz=11.5)
    s+=tx(320,246,'A rule of thumb, not a measurement.',12)
    return mk('640 262',s,L4)
def bound_tall():
    s=DEFS+rb(20,8,320,70,['Play the game and watch GPU','usage in Task Manager,','Performance, GPU'],sz=12)
    s+=ln(130,78,90,108)+ln(230,78,270,108)
    s+=rb(10,108,160,48,['High usage,','low frame rate'],sz=12)+ln(90,156,90,176)+rb(10,176,160,96,['The GPU is the limit','Lower the resolution','or graphics settings'],acc=True,sz=11.5)
    s+=rb(190,108,160,48,['Low usage,','low frame rate'],sz=12)+ln(270,156,270,176)+rb(190,176,160,96,['Something else is','the limit','The CPU, a frame cap','or the wrong GPU'],acc=True,sz=11.5)
    s+=tx(180,298,'A rule of thumb, not a measurement.',12)
    return mk('360 314',s,L4,True)
WIDE=[sym_wide(),ord_wide(),tdr_wide(),bound_wide()]
TALL=[sym_tall(),ord_tall(),tdr_tall(),bound_tall()]

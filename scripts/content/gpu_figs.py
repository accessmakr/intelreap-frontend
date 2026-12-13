"""Four diagrams for 'What Is a GPU?'. Wide and tall drawn separately. Page order:
1 CPU vs GPU (TechTarget, Unity); 2 rendering pipeline (Unity); 3 integrated, discrete and cloud (Unity, Intel, TechTarget); 4 where to find your GPU (Microsoft, Apple)."""
from svgkit import *
from dns_figs import rb,mt,mk
A='var(--color-accent-primary,#0ea5e9)'
def sq(x,y,w,h,acc=False):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{A if acc else "currentColor"}" fill-opacity="{0.45 if acc else 0.18}" stroke="{A if acc else "currentColor"}" stroke-opacity="0.6"/>'
# ---- 1 CPU vs GPU
L1='A CPU has fewer, faster cores that work through tasks in order; a GPU has hundreds or thousands of smaller cores that split a large job into many parts at once'
def cg_wide():
    s=tx(160,16,'CPU',13,'middle',0.95,700)+tx(480,16,'GPU',13,'middle',0.95,700)
    for i in range(4): s+=sq(40+i*66,34,56,56)
    s+=mt(160,118,['Fewer, faster cores','Tasks mostly in order'],12,'middle',0.9)
    for r in range(4):
        for c in range(12): s+=sq(342+c*23,34+r*17,18,12,True)
    s+=mt(480,118,['Many small cores','One job split into many parts'],12,'middle',0.9)
    s+=tx(320,166,'They work together: the CPU runs the logic and sends parallel work to the GPU.',12)
    return mk('640 182',s,L1)
def cg_tall():
    s=tx(180,16,'CPU',13,'middle',0.95,700)
    for i in range(4): s+=sq(52+i*66,28,56,44)
    s+=mt(180,96,['Fewer, faster cores','Tasks mostly in order'],12.5)
    s+=tx(180,142,'GPU',13,'middle',0.95,700)
    for r in range(4):
        for c in range(12): s+=sq(28+c*25,154+r*17,20,12,True)
    s+=mt(180,238,['Many small cores','One job split into many parts'],12.5)
    s+=mt(180,274,['They work together: the CPU runs the logic','and sends parallel work to the GPU.'],12)
    return mk('360 302',s,L1,True)
# ---- 2 rendering pipeline
L2='Rendering one frame: the CPU submits draw calls, vertices are transformed, triangles are rasterised, pixels are shaded, and the image is written out'
S2=[('1 Submit',['CPU sends','draw calls']),('2 Vertices',['Shaders position','mesh points']),('3 Rasterise',['Triangles become','fragments']),('4 Shade',['Colour from','textures, light']),('5 Output',['Written to the','frame buffer'])]
def pipe_wide():
    s=DEFS
    for i,(n,c) in enumerate(S2):
        x=8+i*126; s+=rb(x,10,112,44,[n],acc=(i==3),sz=12)
        if i<4: s+=ln(x+112,32,x+126,32)
        s+=mt(x+56,80,c,11,'middle',0.85)
    s+=tx(320,148,'A game repeats this dozens of times every second.',12)
    return mk('640 162',s,L2)
def pipe_tall():
    s=DEFS; y=8
    for i,(n,c) in enumerate(S2):
        s+=rb(20,y,320,60,[n,' '.join(c)],acc=(i==3),sz=13); y+=60
        if i<4: s+=ln(180,y,180,y+16); y+=20
    s+=mt(180,y+26,['A game repeats this dozens','of times every second.'],12.5)
    return mk('360 %d'%(y+60),s,L2,True)
# ---- 3 types
L3='Integrated GPUs sit on the CPU chip and share system memory; discrete GPUs have their own card and memory; cloud GPUs run in a data centre'
T3=[('Integrated',['On the CPU chip','or package','Shares system RAM','Lower power and heat'],False),('Discrete',['On its own card','or module','Dedicated VRAM','More power, may need cooling'],True),('Cloud',['In a data centre','used remotely','Allocated GPU memory','run by the provider'],False)]
def types_wide():
    s=DEFS
    for i,(n,c,acc) in enumerate(T3):
        x=8+i*211; s+=rb(x,10,190,40,[n],acc=acc,sz=13)+mt(x+95,76,c,11.5,'middle',0.88)
    s+=tx(320,176,'A hybrid laptop pairs an integrated GPU with a discrete one.',12)
    return mk('640 192',s,L3)
def types_tall():
    s=DEFS; y=8
    TL=[['On the CPU chip or package','Shares system RAM. Lower power and heat'],['On its own card or module','Dedicated VRAM. More power, may need cooling'],['In a data centre, used remotely','Allocated GPU memory, run by the provider']]
    for i,(n,c,acc) in enumerate(T3):
        s+=rb(20,y,320,100,[n]+TL[i],acc=acc,sz=12.5); y+=112
    s+=mt(180,y+12,['A hybrid laptop pairs an integrated','GPU with a discrete one.'],12.5)
    return mk('360 %d'%(y+56),s,L3,True)
# ---- 4 where to find it
L4='Where to look: Task Manager or Display settings on Windows, System Settings, General, About or System Report on a Mac, Settings, About phone on a phone, and the checker on this page for what your browser sees'
F4=[('Windows',['Task Manager,','Performance, GPU']),('Mac',['System Settings,','General, About']),('Phone',['Settings, About,','then a model lookup']),('Your browser',['The checker on','this page'])]
def find_wide():
    s=DEFS
    for i,(n,c) in enumerate(F4):
        x=8+i*158; s+=rb(x,10,148,44,[n],acc=(i==3),sz=13)+mt(x+74,80,c,11.5,'middle',0.88)
    s+=tx(320,148,'Each shows the GPU from a different angle.',12)
    return mk('640 162',s,L4)
def find_tall():
    s=DEFS; y=8
    for i,(n,c) in enumerate(F4):
        s+=rb(20,y,320,60,[n,' '.join(c)],acc=(i==3),sz=13); y+=72
    s+=mt(180,y+10,['Each shows the GPU from a','different angle.'],12.5)
    return mk('360 %d'%(y+50),s,L4,True)
WIDE=[cg_wide(),pipe_wide(),types_wide(),find_wide()]
TALL=[cg_tall(),pipe_tall(),types_tall(),find_tall()]

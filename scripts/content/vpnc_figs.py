"""Four diagrams for 'What Is a VPN Concentrator?'. Wide (desktop) and tall (phone) are drawn separately for the same concept.
Page order = drawing order: 1 life of one VPN session (NIST SP 800-77r1 s3); 2 forms the VPN gateway role takes (NIST s2.4.1, Cisco, Check Point, AWS);
3 remote access vs site-to-site (NIST s2.4); 4 placement and inspection (NIST s2.4.2, s3.1)."""
from svgkit import *
from dns_figs import rb,mt,mk
A='var(--color-accent-primary,#0ea5e9)'
# ---- 1 life of one session
L1='One VPN session at a gateway: connect, authenticate, configure, carry traffic, then maintain the tunnel'
S1=[('1 Connect',['IKE_SA_INIT:','keys agreed']),('2 Authenticate',['IKE_AUTH: certificate,','EAP or shared key']),('3 Configure',['Internal address','and DNS given']),('4 Carry traffic',['ESP encrypts','the traffic']),('5 Maintain',['Rekey, keepalive','and close'])]
def life_wide():
    s=DEFS
    for i,(n,c) in enumerate(S1):
        x=8+i*126; s+=rb(x,10,112,44,[n],acc=(i==3),sz=11.5)
        if i<4: s+=ln(x+112,32,x+126,32)
        s+=mt(x+56,80,c,11,'middle',0.85)
    s+=tx(320,148,'Key exchange is CPU intensive, so a gateway with many users spends effort on every new connection.',12)
    return mk('640 162',s,L1)
def life_tall():
    s=DEFS; y=8
    for i,(n,c) in enumerate(S1):
        s+=rb(20,y,320,62,[n,' '.join(c)],acc=(i==3),sz=13); y+=62
        if i<4: s+=ln(180,y,180,y+16); y+=20
    s+=mt(180,y+26,['Key exchange is CPU intensive, so every','new connection costs the gateway effort.'],12.5)
    return mk('360 %d'%(y+60),s,L1,True)
# ---- 2 forms of the VPN gateway role
L2='A VPN gateway is a role, not one kind of box: it can be a dedicated concentrator, a feature of a firewall or router, or a managed cloud service'
F2=[('Dedicated concentrator',['e.g. Cisco VPN 3000','(no longer sold)']),('Firewall feature',['e.g. Check Point,','pfSense']),('Router feature',['NIST: may be part','of a router']),('Cloud service',['e.g. AWS','Site-to-Site VPN'])]
def forms_wide():
    s=DEFS+rb(200,8,240,40,['VPN gateway role'],acc=True,sz=13)
    for i,(n,c) in enumerate(F2):
        x=8+i*158; s+=ln(320,48,x+70,92)+rb(x,92,140,44,[n],sz=11.5)+mt(x+70,160,c,11,'middle',0.85)
    s+=tx(320,214,'Same job in each case: terminate encrypted tunnels, authenticate, and pass traffic to the inside.',12)
    return mk('640 228',s,L2)
def forms_tall():
    s=DEFS+rb(60,8,240,40,['VPN gateway role'],acc=True,sz=13); y=84
    s+=ln(180,48,180,y-4)
    for i,(n,c) in enumerate(F2):
        s+=rb(20,y,320,58,[n,' '.join(c)],sz=13); y+=58
        if i<3: y+=12
    s+=mt(180,y+26,['Same job in each form: terminate','tunnels, authenticate, pass traffic in.'],12.5)
    return mk('360 %d'%(y+56),s,L2,True)
# ---- 3 remote access vs site-to-site
L3='Remote access connects individual users to a network; site-to-site connects two networks through one tunnel between two gateways'
def topo_wide():
    s=DEFS+tx(8,16,'Remote access: each user opens a tunnel to the gateway',12,'start',0.9,700)
    for i,(n,acc) in enumerate((('Remote users',False),('Internet',False),('Concentrator',True),('Internal network',False))):
        x=8+i*160; s+=rb(x,26,136,44,[n],acc=acc,sz=12)
        if i<3: s+=ln(x+136,48,x+160,48)
    s+=tx(8,116,'Site to site: two gateways keep one tunnel open between two networks',12,'start',0.9,700)
    for i,(n,acc) in enumerate((('Branch network',False),('Gateway',True),('Gateway',True),('Head office',False))):
        x=8+i*160; s+=rb(x,126,136,44,[n],acc=acc,sz=12)
        if i<3: s+=ln(x+136,148,x+160,148)
    s+=tx(320,196,'Site to site is usually invisible to users; remote access needs a client and a login.',12)
    return mk('640 210',s,L3)
def topo_tall():
    s=DEFS+tx(14,18,'Remote access',13,'start',0.9,700); y=28
    for i,(n,acc) in enumerate((('Remote users',False),('Internet',False),('Concentrator',True),('Internal network',False))):
        s+=rb(60,y,240,40,[n],acc=acc,sz=12.5); y+=40
        if i<3: s+=ln(180,y,180,y+12); y+=16
    y+=22; s+=tx(14,y,'Site to site',13,'start',0.9,700); y+=10
    for i,(n,acc) in enumerate((('Branch network',False),('Gateway',True),('Gateway',True),('Head office',False))):
        s+=rb(60,y,240,40,[n],acc=acc,sz=12.5); y+=40
        if i<3: s+=ln(180,y,180,y+12); y+=16
    s+=mt(180,y+26,['Site to site is usually invisible to users;','remote access needs a client and a login.'],12.5)
    return mk('360 %d'%(y+56),s,L3,True)
# ---- 4 placement and inspection
L4='Placement: whatever sits in front must let the key exchange through on UDP 500 and 4500, and the design decides where decrypted traffic is inspected'
def place_wide():
    s=DEFS
    for i,(n,acc) in enumerate((('Remote user',False),('Internet',False),('Concentrator',True),('Internal network',False))):
        x=8+i*160; s+=rb(x,12,136,46,[n],acc=acc,sz=12)
        if i<3: s+=ln(x+136,35,x+160,35)
    s+=tx(380,90,'Key exchange must reach it on UDP 500 and 4500',11.5,'end',0.9,700)
    s+=ln(396,58,396,118)+rb(328,118,136,46,['Firewall'],sz=12)+ln(464,141,488,141)+rb(488,118,136,46,['Internet'],sz=12)
    s+=mt(170,126,['Full tunnel: traffic not meant for','the organisation goes to the','firewall for inspection'],11.5,'middle',0.9)
    s+=tx(320,196,'Placement has security, functionality and performance effects, so it is a design decision.',12)
    return mk('640 210',s,L4)
def place_tall():
    s=DEFS; y=8
    for i,(n,acc) in enumerate((('Remote user',False),('Internet',False),('Concentrator',True),('Internal network',False))):
        s+=rb(60,y,240,40,[n],acc=acc,sz=12.5); y+=40
        if i<3: s+=ln(180,y,180,y+14); y+=18
        if i==1: s+=tx(190,y-6,'UDP 500 and 4500',11.5,'start',0.9,700)
    y+=10; s+=mt(180,y+8,['Full tunnel: traffic not meant for the','organisation goes to the firewall'],12,'middle',0.9); y+=40
    s+=rb(60,y,240,40,['Firewall (inspection)'],sz=12.5); y+=40+14; s+=ln(180,y-14,180,y+2)+rb(60,y+2,240,40,['Internet'],sz=12.5); y+=42
    s+=mt(180,y+26,['Placement is a design decision with','security and performance effects.'],12.5)
    return mk('360 %d'%(y+56),s,L4,True)
WIDE=[life_wide(),forms_wide(),topo_wide(),place_wide()]
TALL=[life_tall(),forms_tall(),topo_tall(),place_tall()]

"""Three diagrams for 'What Is VPN Passthrough?'. Wide (desktop) and tall (phone) drawn separately for the same concept.
Page order: 1 why NAT trips on port-less protocols (IANA, Cisco RV34x, NIST); 2 passthrough vs a VPN router (OpenVPN blog, Cisco RV34x); 3 troubleshooting order."""
from svgkit import *
from dns_figs import rb,mt,mk
A='var(--color-accent-primary,#0ea5e9)'
# ---- 1 NAT and port-less protocols
L1='A NAT router matches replies by port number, which TCP and UDP carry and GRE and ESP do not, so those need passthrough or NAT traversal'
def nat_wide():
    s=DEFS+rb(8,40,120,56,['Your device','VPN client'],sz=12)+rb(260,40,120,56,['Router','NAT'],acc=True,sz=12)+rb(512,40,120,56,['VPN server'],sz=12)
    s+=ln(128,56,260,56)+ln(380,56,512,56)+ln(128,82,260,82)+ln(380,82,512,82)
    s+=tx(194,46,'TCP or UDP',11,'middle',0.9)+tx(446,46,'port numbers',11,'middle',0.9)+tx(194,100,'GRE or ESP',11,'middle',0.9,700)+tx(446,100,'no port numbers',11,'middle',0.9,700)
    s+=tx(320,138,'With ports, NAT can match each reply to the right device.',12)+tx(320,158,'Without ports it needs passthrough, or the VPN wraps ESP in UDP (NAT traversal).',12)
    return mk('640 176',s,L1)
def nat_tall():
    s=DEFS+rb(60,8,240,48,['Your device','VPN client'],sz=12.5)+ln(180,56,180,80)+tx(190,72,'TCP or UDP: ports',11.5,'start',0.9)
    s+=rb(60,80,240,48,['Router (NAT)'],acc=True,sz=12.5)+ln(180,128,180,152)+tx(190,144,'GRE or ESP: no ports',11.5,'start',0.9,700)
    s+=rb(60,152,240,48,['VPN server'],sz=12.5)
    s+=mt(180,230,['With ports, NAT matches each reply.','Without ports it needs passthrough,','or the VPN wraps ESP in UDP.'],12.5)
    return mk('360 290',s,L1,True)
# ---- 2 passthrough vs VPN router
L2='With passthrough the VPN tunnel starts on your device and the router only lets it through; with a VPN router the tunnel starts on the router'
def vs_wide():
    s=DEFS+tx(8,16,'VPN passthrough: the tunnel starts on the device',12,'start',0.9,700)
    for i,(n,acc) in enumerate((('Laptop (VPN client)',True),('Router (lets it through)',False),('VPN server',False))):
        x=8+i*212; s+=rb(x,26,196,44,[n],acc=acc,sz=12)
        if i<2: s+=ln(x+196,48,x+212,48)
    s+=tx(8,108,'VPN router: the tunnel starts on the router',12,'start',0.9,700)
    for i,(n,acc) in enumerate((('Laptop (no VPN app)',False),('Router (VPN client)',True),('VPN server',False))):
        x=8+i*212; s+=rb(x,118,196,44,[n],acc=acc,sz=12)
        if i<2: s+=ln(x+196,140,x+212,140)
    s+=tx(320,196,'Passthrough encrypts nothing; a VPN router encrypts for every device behind it.',12)
    return mk('640 210',s,L2)
def vs_tall():
    s=DEFS+tx(14,18,'VPN passthrough',13,'start',0.9,700); y=28
    for i,(n,acc) in enumerate((('Laptop (VPN client)',True),('Router (lets it through)',False),('VPN server',False))):
        s+=rb(60,y,240,40,[n],acc=acc,sz=12.5); y+=40
        if i<2: s+=ln(180,y,180,y+12); y+=16
    y+=22; s+=tx(14,y,'VPN router',13,'start',0.9,700); y+=10
    for i,(n,acc) in enumerate((('Laptop (no VPN app)',False),('Router (VPN client)',True),('VPN server',False))):
        s+=rb(60,y,240,40,[n],acc=acc,sz=12.5); y+=40
        if i<2: s+=ln(180,y,180,y+12); y+=16
    s+=mt(180,y+26,['Passthrough encrypts nothing. A VPN','router encrypts for every device.'],12.5)
    return mk('360 %d'%(y+56),s,L2,True)
# ---- 3 troubleshooting order
L3='When a VPN will not connect from home, test another network first, then the protocol, NAT traversal and passthrough, double NAT, and last the firewall'
S3=[('1 Other network',['Works on a hotspot:','home network']),('2 Protocol',['PPTP, L2TP or','IPsec without NAT-T?']),('3 Passthrough',['Toggle the','matching setting']),('4 Double NAT',['Modem and router','both doing NAT?']),('5 Firewall',['TCP 1723 and GRE','for PPTP'])]
def flow_wide():
    s=DEFS
    for i,(n,c) in enumerate(S3):
        x=8+i*126; s+=rb(x,10,112,44,[n],acc=(i==2),sz=11.5)
        if i<4: s+=ln(x+112,32,x+126,32)
        s+=mt(x+56,80,c,11,'middle',0.85)
    s+=tx(320,148,'Work down the list: each step rules out one cause before you change the next setting.',12)
    return mk('640 162',s,L3)
def flow_tall():
    s=DEFS; y=8
    for i,(n,c) in enumerate(S3):
        s+=rb(20,y,320,62,[n,' '.join(c)],acc=(i==2),sz=13); y+=62
        if i<4: s+=ln(180,y,180,y+16); y+=20
    s+=mt(180,y+26,['Each step rules out one cause.'],12.5)
    return mk('360 %d'%(y+46),s,L3,True)
# ---- 3 which protocol needs passthrough (decision)
L4='Which protocol you use decides the answer: PPTP needs passthrough, IPsec and L2TP need it only without NAT traversal, and OpenVPN, WireGuard and SSTP never do'
D4=[('PPTP',['Passthrough needed','GRE has no ports']),('IPsec or L2TP/IPsec',['Needed only without','NAT traversal']),('OpenVPN, WireGuard, SSTP',['Not needed','ordinary UDP or TCP'])]
def decide_wide():
    s=DEFS+rb(190,8,260,40,['Which protocol does your VPN use?'],acc=True,sz=12.5)
    for i,(n,c) in enumerate(D4):
        x=8+i*211; cx=x+95; s+=ln(320,48,cx,84)+rb(x,84,190,40,[n],sz=12)+ln(cx,124,cx,148)+rb(x,148,190,56,c,acc=(i==0),sz=11.5)
    s+=tx(320,230,'Check the protocol first; the router setting only matters for the first two.',12)
    return mk('640 244',s,L4)
def decide_tall():
    s=DEFS+rb(40,8,280,40,['Which protocol does your VPN use?'],acc=True,sz=12.5); y=64
    for i,(n,c) in enumerate(D4):
        s+=(ln(180,y-14,180,y) if i==0 else '')+rb(40,y,280,40,[n],sz=12.5)+ln(180,y+40,180,y+54)+rb(40,y+54,280,56,c,acc=(i==0),sz=12); y+=110+(16 if i==0 else 22)
    s+=mt(180,y+14,['The router setting only matters','for the first two.'],12.5)
    return mk('360 %d'%(y+46),s,L4,True)
WIDE=[nat_wide(),vs_wide(),decide_wide(),flow_wide()]
TALL=[nat_tall(),vs_tall(),decide_tall(),flow_tall()]

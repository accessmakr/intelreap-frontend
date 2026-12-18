"""Four diagrams for 'How to Protect Your Privacy Online'. Wide and tall drawn separately, same words in both. Page order:
1 who can see what (section 01); 2 what Incognito changes (03, Chrome Help); 3 the DNS path, plain and encrypted (04, RFC 9076, Mozilla); 4 what a VPN changes (04, EFF)."""
from svgkit import *
from dns_figs import rb,mt,mk
# ---- 1 who can see what
L1='Six observers of your online activity and what each can usually see: websites and embedded trackers see your IP address, browser details and cookies; your network and ISP see domain names and timing; your DNS resolver sees every domain you look up; a VPN provider sees all of your traffic; apps and ad networks see your advertising ID and permissions; data brokers hold records from other sources'
OBS=[('Websites and embedded trackers','your IP, browser details, cookies'),('Your network and ISP','domain names and timing (HTTPS)'),('Your DNS resolver','every domain you look up'),('A VPN provider, if you use one','all of your traffic'),('Apps and ad networks','advertising ID, permissions'),('Data brokers','records from other sources')]
def obs_wide():
    s=DEFS+rb(8,110,92,60,['You'],acc=True,sz=13)
    for i,(n,c) in enumerate(OBS):
        y=8+i*44; s+=ln(100,140,250,y+20)+rb(250,y,380,40,[n,c],sz=11)
    return mk('640 276',s,L1)
def obs_tall():
    s=DEFS+rb(130,6,100,38,['You'],acc=True,sz=13); y=62
    s+=ln(130,25,20,25,arrow=False)
    for i,(n,c) in enumerate(OBS):
        s+=rb(34,y,306,50,[n,c],sz=11.5)+ln(20,y+25,34,y+25)
        y+=58
    s+=ln(20,25,20,y-58+25,arrow=False)
    return mk('360 %d'%(y+4),s,L1,True)
# ---- 2 what Incognito changes (Chrome Help)
L2='What Incognito changes: Chrome keeps no record of sites or site data on your device after you close it, but websites you visit, the network owner such as a school or employer, and your ISP may still observe your activity'
def inc_wide():
    s=DEFS+rb(200,6,240,36,['Incognito window'],sz=12.5)+ln(270,42,160,80)+ln(370,42,480,80)
    s+=rb(20,80,280,72,['Limited on your device','Chrome keeps no record of sites','or site data after you close it'],acc=True,sz=11.5)
    s+=rb(340,80,280,72,['Still observable','Websites you visit, the network','owner and your ISP'],sz=11.5)
    s+=tx(320,182,'Source: Google Chrome Help.',12)
    return mk('640 198',s,L2)
def inc_tall():
    s=DEFS+rb(80,6,200,36,['Incognito window'],sz=12.5)+ln(180,42,180,62)
    s+=rb(14,62,312,76,['Limited on your device','Chrome keeps no record of sites','or site data after you close it'],acc=True,sz=12)
    s+=rb(14,160,312,76,['Still observable','Websites you visit, the network','owner and your ISP'],sz=12)
    s+=ln(280,24,342,24,arrow=False)+ln(342,24,342,198,arrow=False)+ln(342,198,326,198)
    s+=mt(180,262,['Source: Google Chrome Help.'],12)
    return mk('360 280',s,L2,True)
# ---- 3 DNS path (RFC 9076, Mozilla)
L3='The DNS path: with plain DNS your device asks the resolver, the network path can read the queries and the resolver sees every query; with encrypted DNS the network path sees encrypted queries but the resolver still sees every query'
P1=[['Your device','asks for an address'],['Network path','queries are readable'],['Resolver','sees every query']]
P2=[['Your device','asks for an address'],['Network path','queries are encrypted'],['Resolver','still sees every query']]
def dns_wide():
    s=DEFS+tx(15,18,'Plain DNS',12.5,'start',0.9)
    for i,c in enumerate(P1):
        x=15+i*215; s+=rb(x,26,190,52,c,acc=False,sz=11.5)
        if i<2: s+=ln(x+190,52,x+215,52)
    s+=tx(15,122,'Encrypted DNS',12.5,'start',0.9)
    for i,c in enumerate(P2):
        x=15+i*215; s+=rb(x,130,190,52,c,acc=(i==1),sz=11.5)
        if i<2: s+=ln(x+190,156,x+215,156)
    s+=tx(320,212,'Encrypted DNS hides queries from the network path, not from the resolver.',12)
    return mk('640 228',s,L3)
def dns_tall():
    s=DEFS+tx(20,16,'Plain DNS',12.5,'start',0.9); y=26
    for i,c in enumerate(P1):
        s+=rb(30,y,300,50,c,sz=12); y+=50
        if i<2: s+=ln(180,y,180,y+12); y+=14
    y+=18; s+=tx(20,y,'Encrypted DNS',12.5,'start',0.9); y+=10
    for i,c in enumerate(P2):
        s+=rb(30,y,300,50,c,acc=(i==1),sz=12); y+=50
        if i<2: s+=ln(180,y,180,y+12); y+=14
    s+=mt(180,y+24,['Encrypted DNS hides queries from the','network path, not from the resolver.'],12)
    return mk('360 %d'%(y+60),s,L3,True)
# ---- 4 what a VPN changes (EFF)
L4='What a VPN changes: without a VPN your ISP sees domain names and timing and websites see your IP address; with a VPN your ISP no longer sees your traffic, the VPN provider sees all of it, and websites see the VPN address'
W1=[['Your device','sends traffic'],['Your ISP','domain names and timing'],['Website','sees your IP address']]
W2=[['Your device','sends traffic'],['Your ISP','your traffic is hidden'],['VPN provider','sees all of it'],['Website','sees the VPN address']]
def vpn_wide():
    s=DEFS+tx(15,18,'Without a VPN',12.5,'start',0.9)
    for i,c in enumerate(W1):
        x=15+i*215; s+=rb(x,26,190,52,c,sz=11.5)
        if i<2: s+=ln(x+190,52,x+215,52)
    s+=tx(15,122,'With a VPN',12.5,'start',0.9)
    for i,c in enumerate(W2):
        x=11+i*160; s+=rb(x,130,138,52,c,acc=(i==2),sz=11)
        if i<3: s+=ln(x+138,156,x+160,156)
    s+=tx(320,212,'A VPN moves trust from your ISP to the VPN provider.',12)
    return mk('640 228',s,L4)
def vpn_tall():
    s=DEFS+tx(20,16,'Without a VPN',12.5,'start',0.9); y=26
    for i,c in enumerate(W1):
        s+=rb(30,y,300,50,c,sz=12); y+=50
        if i<2: s+=ln(180,y,180,y+12); y+=14
    y+=18; s+=tx(20,y,'With a VPN',12.5,'start',0.9); y+=10
    for i,c in enumerate(W2):
        s+=rb(30,y,300,50,c,acc=(i==2),sz=12); y+=50
        if i<3: s+=ln(180,y,180,y+12); y+=14
    s+=mt(180,y+24,['A VPN moves trust from your ISP','to the VPN provider.'],12)
    return mk('360 %d'%(y+60),s,L4,True)
WIDE=[obs_wide(),inc_wide(),dns_wide(),vpn_wide()]
TALL=[obs_tall(),inc_tall(),dns_tall(),vpn_tall()]

"""Four diagrams for 'What Is My DNS Server?'. Wide and tall drawn separately from the same strings.
Page order: 1 how the test works; 2 device, router, resolver; 3 the DNS line in ipconfig /all; 4 which setting wins."""
from svgkit import *
from dns_figs import rb,mt,mk
L1='How the test works: your browser asks for a brand new name, your DNS resolver asks the test server for it, and the test server reports which resolver asked'
C1=[['1. Your browser','asks for a new name'],['2. Your resolver','asks the test server'],['3. The test server','notes who asked']]
F1NOTE='The name is new, so no cache can answer it.'
L2='Where DNS settings live: your device usually asks the router, the router forwards to a resolver run by your provider or a public service, and that resolver is the one the wider internet sees'
C2=[['Your device','often lists','192.168.x.x'],['Your router','forwards the','question'],['The resolver','your provider or','a public service']]
F2NOTE=['A device can also be set to skip the router','and ask a resolver directly.']
L3='Reading ipconfig /all: find the adapter in use, then the DNS Servers line under it; a second address may follow on the next line'
C3=[['Wireless LAN adapter Wi-Fi:','the adapter in use'],['IPv4 Address . . : 192.168.1.23','your device'],['Default Gateway . : 192.168.1.1','your router'],['DNS Servers . . . : 192.168.1.1','the line to read']]
F3NOTE='Example output, shortened. Your addresses will differ.'
L4='Which DNS setting wins for a lookup made in a browser: a secure DNS setting in the browser, then a VPN or private DNS setting on the device, then a manual server on the device, then whatever the router hands out'
C4=[['Browser secure DNS','if it is on'],['VPN or Private DNS','if active'],['Manual DNS on the device','if set'],['What the router hands out','the default']]
F4NOTE=['My general guide, not a rule for every system.','The test shows what really answered.']
def row_w(C,label,note,acc):
    s=DEFS
    for i,c in enumerate(C):
        x=8+i*218; s+=rb(x,16,188,70,c,acc=(i==acc),sz=12.5)
        if i<len(C)-1: s+=ln(x+188,51,x+218,51)
    if isinstance(note,str): note=[note]
    s+=mt(320,122,note,12)
    return mk('640 158',s,label)
def col_t(C,label,note,acc):
    s=DEFS
    for i,c in enumerate(C):
        y=8+i*102; s+=rb(50,y,260,74,c,acc=(i==acc),sz=12.5)
        if i<len(C)-1: s+=ln(180,y+74,180,y+102)
    y=8+len(C)*102
    if isinstance(note,str): note=[note]
    s+=mt(180,y+6,note,12)
    return mk(f'360 {y+44}',s,label,True)
def ip_w():
    s=DEFS
    for i,(a,b) in enumerate(C3):
        y=10+i*46; s+=rb(10,y,390,38,[a],acc=(i==3),sz=12.5)+ln(404,y+19,436,y+19)+tx(446,y+23,b,12.5,'start',0.9)
    s+=tx(320,214,F3NOTE,12)
    return mk('640 228',s,L3)
def ip_t():
    s=DEFS
    for i,(a,b) in enumerate(C3):
        y=8+i*70; s+=rb(14,y,332,36,[a],acc=(i==3),sz=12)+tx(180,y+54,b,12,'middle',0.9)
    s+=tx(180,302,F3NOTE,11.5)
    return mk('360 318',s,L3,True)
WIDE=(row_w(C1,L1,F1NOTE,2),row_w(C2,L2,F2NOTE,2),ip_w(),None)
def stack_w():
    s=DEFS
    for i,c in enumerate(C4):
        y=10+i*66; s+=rb(170,y,300,48,c,acc=(i==0),sz=12.5)
        if i<3: s+=ln(320,y+48,320,y+66)
    s+=mt(320,286,F4NOTE,12)
    return mk('640 316',s,L4)
WIDE=WIDE[:3]+(stack_w(),)
TALL=(col_t(C1,L1,F1NOTE,2),col_t(C2,L2,F2NOTE,2),ip_t(),col_t(C4,L4,F4NOTE,0))

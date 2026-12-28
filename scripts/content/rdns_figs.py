"""Four diagrams for the reverse DNS article, in page order. Wide and tall use the same strings."""
from svgkit import *
from dns_figs import rb,mt,mk
L1='Forward DNS turns a name into an address; reverse DNS turns an address into a name, using a separate record'
L2='The reverse name is the address written backwards with in-addr.arpa on the end'
L3='A receiving mail server looks up the name for the sending address, then looks that name up again and compares the addresses'
L4='You ask your host or provider, who manages the address, to add the PTR record to the reverse zone'
C1=[['mail.example.com','the name'],['203.0.113.10','the address'],['mail.example.com','the same name']]
N1=['First arrow: the A record.','Second arrow: the PTR record.']
C2=[['203.0.113.10','the address'],['10.113.0.203','written backwards'],['10.113.0.203.in-addr.arpa','the name asked']]
N2=['IPv6 works the same way, one','hex digit at a time, under ip6.arpa.']
C3=[['Mail arrives from','203.0.113.10'],['PTR lookup gives','mail.example.com'],['Look that name up','203.0.113.10'],['Same address?','the check passes']]
N3=['A missing name or a different','address fails the check.']
C4=[['You','ask for the name'],['Your host or provider','manages the address'],['Reverse zone','gets the PTR record']]
N4=['Your own domain settings','cannot create a PTR record.']
def wide(C,label,note,acc):
    n=len(C); w={2:260,3:188}.get(n,138); gap=(624-n*w)/(n-1); s=DEFS
    for i,c in enumerate(C):
        x=8+i*(w+gap); s+=rb(x,16,w,70,c,acc=(i==acc),sz=12.5 if n<4 else 11)
        if i<n-1: s+=ln(x+w,51,x+w+gap,51)
    s+=mt(320,122,note,12)
    return mk('640 158',s,label)
def tall(C,label,note,acc):
    s=DEFS
    for i,c in enumerate(C):
        y=8+i*102; s+=rb(50,y,260,74,c,acc=(i==acc),sz=12.5)
        if i<len(C)-1: s+=ln(180,y+74,180,y+102)
    y=8+len(C)*102; s+=mt(180,y+6,note,12)
    return mk(f'360 {y+44}',s,label,True)
_D=[(C1,L1,N1,1),(C2,L2,N2,2),(C3,L3,N3,3),(C4,L4,N4,1)]
WIDE=tuple(wide(*d) for d in _D); TALL=tuple(tall(*d) for d in _D)

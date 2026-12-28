"""Four diagrams for the device IP article, page order. Wide and tall use the same strings."""
from svgkit import *
from dns_figs import rb,mt,mk
from rdns_figs import wide,tall
_D=[
([['192.168.1.1','the router'],['.2 to .199','handed out automatically'],['.200 to .254','room for fixed addresses']],
 'An example home network: the router, the automatic range, and room above it for fixed addresses',['An example only. Your router’s','range may be different.'],2),
([['Reservation','set once on the router'],['Device stays automatic','no settings to type'],['Same address','each time it connects']],
 'A router reservation keeps a device on automatic settings and gives it the same address every time',['A manual address is typed on','the device and stays with it.'],0),
([['IP address','this device'],['Subnet mask','size of the network'],['Gateway','the router'],['DNS server','looks up names']],
 'A manual setup needs four values: IP address, subnet mask, gateway and DNS server',['A wrong gateway or DNS server','can cut off the internet.'],0),
([['No connection','after saving'],['Switch to automatic','get back online'],['Check the values','and the range'],['Try again','with a free address']],
 'If the connection drops after saving, switch back to automatic, check the values, then try a free address',['Switching back to automatic','undoes the change.'],1),
]
WIDE=tuple(wide(*d) for d in _D); TALL=tuple(tall(*d) for d in _D)
def _plain(k,phone):
    C,label,note,acc=_D[k]; n=len(C); s=DEFS
    if phone:
        for i,c in enumerate(C): s+=rb(50,8+i*82,260,74,c,acc=(i==acc),sz=12.5)
        y=8+n*82; return mk(f'360 {y+44}',s+mt(180,y+12,note,12),label,True)
    w=(624-(n-1)*8)/n
    for i,c in enumerate(C): s+=rb(8+i*(w+8),16,w,70,c,acc=(i==acc),sz=11 if n>3 else 12.5)
    return mk('640 158',s+mt(320,122,note,12),label)
WIDE=(_plain(0,False),WIDE[1],_plain(2,False),WIDE[3]); TALL=(_plain(0,True),TALL[1],_plain(2,True),TALL[3])

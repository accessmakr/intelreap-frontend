"""Four diagrams for the computer IP article, page order. Wide and tall use the same strings."""
from svgkit import *
from dns_figs import rb,mt,mk
from rdns_figs import wide,tall
_D=[
([['Your computer','local address'],['Your router','public address'],['Website','sees the public one']],
 'A computer holds a local address, and websites see the public address of the router',['Commands show the first.','A web lookup shows the second.'],1),
([['Wi-Fi adapter','its own address'],['Ethernet adapter','its own address'],['VPN or virtual adapter','its own address']],
 'One computer can list several adapters, each with its own address',['Use the one that is connected','and has a gateway.'],None),
([['IPv4 Address','your computer'],['Subnet Mask','size of the network'],['Default Gateway','your router'],['DNS Servers','name lookups']],
 'Four lines to recognise in command output: IPv4 address, subnet mask, default gateway and DNS servers',['Only the first line','is your own address.'],None),
([['192.168, 10, 172.16 to 31','private network'],['127.0.0.1','this computer only'],['169.254','no address supplied'],['Most others','public']],
 'What an address tells you by how it starts: private ranges, loopback, self-assigned and public',['The first numbers','tell you the kind.'],None),
]
def _plain(k,phone):
    C,label,note,_=_D[k]; n=len(C); s=DEFS
    if phone:
        for i,c in enumerate(C): s+=rb(40,8+i*82,280,74,c,sz=12)
        y=8+n*82; return mk(f'360 {y+44}',s+mt(180,y+12,note,12),label,True)
    w=(624-(n-1)*8)/n
    for i,c in enumerate(C): s+=rb(8+i*(w+8),16,w,70,c,sz=10.5 if n>3 else 12.5)
    return mk('640 158',s+mt(320,122,note,12),label)
WIDE=(wide(*_D[0]),_plain(1,False),_plain(2,False),_plain(3,False))
TALL=(tall(*_D[0]),_plain(1,True),_plain(2,True),_plain(3,True))

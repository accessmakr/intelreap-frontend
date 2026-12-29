"""Four diagrams for the phone IP article, page order. Wide and tall use the same strings."""
from svgkit import *
from dns_figs import rb,mt,mk
from rdns_figs import wide,tall
_D=[
([['Wi-Fi address','used inside your home'],['Public address','seen by websites'],['Mobile data address','given by your carrier']],
 'A phone can be tied to three kinds of address: a local Wi-Fi address, the public address websites see, and a mobile data address',['Which one you need depends','on what you are doing.'],None),
([['Your phone','local address'],['Your router','public address'],['Website','sees the router’s']],
 'On Wi-Fi the phone holds a local address and websites see the router’s public address',['Settings shows the first.','A web lookup shows the second.'],1),
([['Your phone','carrier’s address'],['Carrier network','may share addresses'],['Website','sees the carrier’s']],
 'On mobile data the carrier gives the phone an address and may share one public address among many customers',['No home router is involved','on mobile data.'],1),
([['Printer or TV','Wi-Fi address'],['Access list or support','public address'],['Router settings','gateway address']],
 'Choose the address by task: the Wi-Fi address for devices at home, the public address for outside services, the gateway for router settings',['Match the address','to the task.'],None),
]
def _cards(k,phone):
    C,label,note,_=_D[k]; s=DEFS
    if phone:
        for i,c in enumerate(C): s+=rb(50,8+i*82,260,74,c,sz=12.5)
        return mk('360 298',s+mt(180,264,note,12),label,True)
    for i,c in enumerate(C): s+=rb(8+i*212,16,200,70,c,sz=12.5)
    return mk('640 158',s+mt(320,122,note,12),label)
WIDE=(_cards(0,False),wide(*_D[1]),wide(*_D[2]),_cards(3,False))
TALL=(_cards(0,True),tall(*_D[1]),tall(*_D[2]),_cards(3,True))

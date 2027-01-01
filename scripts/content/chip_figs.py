"""Four diagrams for the change-your-IP article, page order. Wide and tall use the same strings."""
from svgkit import *
from dns_figs import rb,mt,mk
from rdns_figs import wide,tall
_D=[
([['Your device','local address'],['Your router','public address'],['Website','sees the public one']],
 'Two addresses can be changed: the local one on your device and the public one your provider gives the router',['Decide which one','you want to change.'],1),
([['Note your address','before anything'],['Make one change','restart, switch or connect'],['Check again','compare the two']],
 'Check the address before a change and again after it, so you know whether it worked',['Change one thing','at a time.'],2),
([['Release','give the address back'],['Ask again','the device requests one'],['Router replies','often with the same one']],
 'Release and renew: the device gives up its local address, asks again, and the router often returns the same one',['This affects the local','address only.'],2),
([['Restart router','may change'],['Switch network','changes'],['Use a VPN','changes what sites see'],['Ask provider','depends on them']],
 'Four ways to get a different public address and how reliable each is',['Only some methods','are certain.'],None),
]
def _cards(phone):
    C,label,note,_=_D[3]; s=DEFS
    if phone:
        for i,c in enumerate(C): s+=rb(40,8+i*82,280,74,c,sz=12)
        return mk('360 380',s+mt(180,346,note,12),label,True)
    for i,c in enumerate(C): s+=rb(8+i*158,16,150,70,c,sz=10.5)
    return mk('640 158',s+mt(320,122,note,12),label)
WIDE=tuple(wide(*d) for d in _D[:3])+(_cards(False),)
TALL=tuple(tall(*d) for d in _D[:3])+(_cards(True),)

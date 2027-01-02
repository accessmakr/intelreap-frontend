"""Four diagrams for the hide-your-IP article, page order. Wide and tall use the same strings."""
from svgkit import *
from dns_figs import rb,mt,mk
from rdns_figs import wide,tall
_D=[
([['You','your address'],['Website','sees your address']],'With no tool in between, a website receives your own public address',['This is the normal case.'],1),
([['You','your address'],['VPN or proxy','takes your place'],['Website','sees its address']],'With a VPN or proxy in between, the website receives the address of that server instead of yours',['The server in the middle','can see who you are.'],1),
([['You','first relay sees you'],['First relay','knows your address'],['Middle relay','knows neither end'],['Exit relay','website sees this one']],'Tor passes traffic through three relays so that no single one knows both you and the website',['No single relay knows','both ends.'],3),
([['WebRTC','in the browser'],['DNS','name lookups'],['IPv6','a second address'],['Sign-ins and cookies','know you anyway']],'Four things that can give you away even when the visible address has changed',['Check these after','hiding your address.'],None),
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

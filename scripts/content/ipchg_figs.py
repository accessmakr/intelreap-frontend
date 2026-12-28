"""Four diagrams for the IP change article, page order. Wide and tall use the same strings."""
from svgkit import *
from dns_figs import rb,mt,mk
from rdns_figs import wide,tall
_D=[
([['Lease starts','address lent'],['Half way','device asks to renew'],['87.5% of the way','asks any server'],['Lease ends','address returns to the pool']],
 'Life of a DHCP lease: the address is lent, renewal is tried half way through, any server is asked later, and the address is released when the lease ends',['A successful renewal restarts','the clock with the same address.'],1),
([['Home Wi-Fi','your provider’s address'],['Mobile data','the carrier’s address'],['VPN on','the VPN’s address']],
 'Moving between networks changes the public address that websites see',['Same phone, three different','addresses for websites.'],0),
([['Your provider','gives the public address'],['Your router','gives local addresses'],['Your device','holds a local address']],
 'Two levels of address: the provider sets the public one and the router sets the local ones',['Either one can change','while the other stays.'],1),
([['Network part','first 64 bits, from provider'],['Device part','last 64 bits, from device']],
 'An IPv6 address has a network half from the provider and a device half that can be temporary and change',['Temporary device parts are replaced','about daily by default.'],1),
]
WIDE=(wide(*_D[0]),wide(*_D[1]),wide(*_D[2]),wide(*_D[3]))
TALL=tuple(tall(*d) for d in _D)
def _halves(phone):
    C,label,note,_=_D[3]
    if phone:
        s=DEFS+rb(50,8,260,74,C[0],sz=12.5)+rb(50,86,260,74,C[1],acc=True,sz=12.5)+mt(180,190,note,12)
        return mk('360 228',s,label,True)
    s=DEFS+rb(8,16,308,70,C[0],sz=12.5)+rb(320,16,312,70,C[1],acc=True,sz=12.5)+mt(320,122,note,12)
    return mk('640 158',s,label)
WIDE=WIDE[:3]+(_halves(False),); TALL=TALL[:3]+(_halves(True),)

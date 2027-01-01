# Research record: find-ip-address-on-windows-mac-linux (P4)

## Mapped queries and where they are answered
| Query | Source | Section |
|---|---|---|
| how to lookup / look up an ip address on a computer | keyword map | windows, mac, linux |
| how to check an ip address of a computer; check ip of a computer | keyword map | windows, mac, linux |
| how do i find out / how can i find my computer's ip address | keyword map | which, windows, mac, linux |
| how to find my ip address on pc | Search Console | windows |
| how to find the ip address of a device connected to my computer | Search Console | others |

## Leading pages read in full, and the gaps they exposed
| Page | They cover | Added here |
|---|---|---|
| engadget.com/2313878/how-to-find-ip-address | public against private, gateway, terminal public IP, Mac Option-click | which, windows, mac |
| tomsguide.com/how-to/how-to-find-your-ip-address | Windows 10 and 11 menu paths, Mac | windows, mac |
| linuxfordevices.com/tutorials/find-your-ip-address-in-linux | ip -br addr, route-selected source, loopback, several addresses | linux, many, read |
Not adopted: terminal public-IP commands that call third-party services (owner's provider-name rule; the tool covers it). Mac Option-click (one general guide only). Chromebook (outside the title; the hub guide covers it).

## Cited pages opened
| URL | Supports |
|---|---|
| https://support.microsoft.com/en-us/windows/experience/connectivity-networking/essential-network-settings-and-tasks-in-windows | Windows Settings path to IPv4 address |
| https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig | ipconfig and /all (opened during D2) |
| https://support.apple.com/guide/mac-help/mchlp2718/mac | System Settings, Network, Details, TCP/IP |
| https://manpages.debian.org/unstable/hostname/hostname.1.en.html | hostname -I omits loopback and IPv6 link-local |
| https://www.rfc-editor.org/rfc/rfc1918 | private ranges (opened during D2) |
| https://www.rfc-editor.org/rfc/rfc3927 | 169.254 self-assigned (opened via its info page) |

## General guidance (no primary source)
Mac terminal commands and port names, ip and netstat commands, Get-NetIPAddress, arp -a behaviour, fault table, administrator rights.

## Not tested
No real computer; the output reader was tested on sample text.

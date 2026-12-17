from scapy.all import ARP, Ether, srp1, conf
from ipaddress import IPv4Address

iface, my_ip, gateway = conf.route.route("0.0.0.0")
card = conf.ifaces.dev_from_networkname(iface)

print("Card mang:", card.name)
print("IPv4:", my_ip)
print("Gateway:", gateway)

if gateway == "0.0.0.0" or not IPv4Address(gateway).is_private:
    print("Gateway khong hop le.")
    raise SystemExit(1)

confirm = input("Dung gateway mang rieng duoc phep? (y/N): ")

if confirm.strip().lower() != "y":
    print("Da huy.")
    raise SystemExit(0)

packet = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(
    pdst=gateway
)

reply = srp1(
    packet,
    iface=card,
    timeout=3,
    verbose=False
)

if reply and ARP in reply and reply[ARP].op == 2:
    if reply[ARP].psrc == gateway:
        print("ARP Reply")
        print("IP:", reply[ARP].psrc)
        print("MAC:", reply[ARP].hwsrc)
    else:
        print("IP phan hoi khong khop gateway.")
else:
    print("No ARP reply")
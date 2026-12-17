from scapy.all import IP, TCP, conf, sniff
from os import getenv

PORT = int(getenv("LAB6_PORT", "8080"))


def find_loopback():
    for card in conf.ifaces.values():
        if "npf_loopback" in card.network_name.lower():
            return card
        if card.name == "lo":
            return card
    raise SystemExit("Khong tim thay Loopback. Kiem tra Npcap.")


def show_packet(packet):
    if IP in packet and TCP in packet:
        ip = packet[IP]
        tcp = packet[TCP]
        print(f"{ip.src}:{tcp.sport} -> {ip.dst}:{tcp.dport} "
              f"Flags={tcp.flags} Len={len(packet)}")


loopback = find_loopback()
sniff(
    iface=loopback,
    filter=f"tcp port {PORT} and ip host 127.0.0.1",
    prn=show_packet,
    count=20,
    timeout=30,
    store=False,
    started_callback=lambda: print(f"Listening for local TCP {PORT} (30 seconds)...")
)
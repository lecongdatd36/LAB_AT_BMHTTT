from pathlib import Path
from scapy.all import IP, ICMP, conf, sniff, wrpcap

OUTPUT = Path(__file__).resolve().parent / "icmp_original.pcap"


def find_loopback():
    for card in conf.ifaces.values():
        if "npf_loopback" in card.network_name.lower():
            return card
        if card.name == "lo":
            return card
    raise SystemExit("Khong tim thay Loopback")


def show_packet(packet):
    if IP in packet and ICMP in packet:
        ip = packet[IP]
        icmp = packet[ICMP]
        print(f"{ip.src} -> {ip.dst} Type={icmp.type} "
              f"ID={icmp.id} Seq={icmp.seq}")


loopback = find_loopback()
OUTPUT.unlink(missing_ok=True)

packets = sniff(
    iface=loopback,
    filter="icmp and src host 127.0.0.1 and dst host 127.0.0.1",
    prn=show_packet,
    count=6,
    timeout=30,
    started_callback=lambda: print("Waiting for local ping...")
)

for packet in packets:
    if ICMP in packet and packet[ICMP].type == 8:
        wrpcap(str(OUTPUT), packet[IP])
        print("Saved:", OUTPUT)
        break
else:
    print("No echo request captured")
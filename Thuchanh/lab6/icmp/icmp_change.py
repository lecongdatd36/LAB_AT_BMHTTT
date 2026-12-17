from pathlib import Path
from scapy.all import IP, ICMP, Raw, rdpcap, wrpcap

BASE = Path(__file__).resolve().parent
INPUT = BASE / "icmp_original.pcap"
OUTPUT = BASE / "icmp_modified.pcap"

if INPUT.exists():
    original = rdpcap(str(INPUT))[0][IP]
    source = "Captured ICMP Echo Request"
else:
    original = IP(src="127.0.0.1", dst="127.0.0.1") / ICMP() / Raw(b"LAB6")
    original = IP(bytes(original))
    source = "Offline sample"

print("Source:", source)
print("Original payload:", bytes(original[ICMP].payload))
print("Original length:", original.len)

modified = original.copy()
modified[ICMP].remove_payload()
modified[ICMP].add_payload(Raw(b"LAB6_MODIFIED"))

del modified[IP].len
del modified[IP].chksum
del modified[ICMP].chksum

modified = IP(bytes(modified))

print("Modified payload:", bytes(modified[ICMP].payload))
print("Modified length:", modified.len)
print("IP checksum:", hex(modified[IP].chksum))
print("ICMP checksum:", hex(modified[ICMP].chksum))

modified.show()

wrpcap(str(OUTPUT), modified)
print("Saved:", OUTPUT)
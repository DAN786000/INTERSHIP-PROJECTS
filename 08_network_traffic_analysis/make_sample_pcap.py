"""Generates a synthetic sample.pcap (normal web/DNS traffic + a port scan + odd DNS)
so you can test the analyzer without capturing real traffic."""
import random
import socket
import struct


def eth_ip(proto, src, dst, l4):
    eth = b"\xaa\xbb\xcc\xdd\xee\xff" + b"\x11\x22\x33\x44\x55\x66" + b"\x08\x00"
    ip = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(l4), random.randint(0, 65535),
                     0, 64, proto, 0, socket.inet_aton(src), socket.inet_aton(dst))
    return eth + ip + l4


def tcp(sport, dport, flags):
    return struct.pack("!HHIIBBHHH", sport, dport, 0, 0, 5 << 4, flags, 8192, 0, 0)


def udp(sport, dport, payload):
    return struct.pack("!HHHH", sport, dport, 8 + len(payload), 0) + payload


def dns_query(name):
    q = struct.pack("!HHHHHH", random.randint(0, 65535), 0x0100, 1, 0, 0, 0)
    for lab in name.split("."):
        q += bytes([len(lab)]) + lab.encode()
    return q + b"\x00" + struct.pack("!HH", 1, 1)


def main(path="sample.pcap"):
    pk, t = [], 1_700_000_000.0
    def add(frame):
        nonlocal t
        t += random.uniform(0.001, 0.05)
        pk.append((t, frame))

    for _ in range(60):  # normal web browsing
        add(eth_ip(6, "192.168.1.10", "93.184.216.34", tcp(random.randint(40000, 60000), 443, 0x02)))
        add(eth_ip(6, "93.184.216.34", "192.168.1.10", tcp(443, 50000, 0x10)))
    for d in ["example.com", "github.com", "openai.com", "example.com"]:
        add(eth_ip(17, "192.168.1.10", "8.8.8.8", udp(53000, 53, dns_query(d))))
    for port in range(1, 41):  # port scan from attacker
        add(eth_ip(6, "10.0.0.99", "192.168.1.10", tcp(44444, port, 0x02)))
    add(eth_ip(17, "192.168.1.55", "8.8.8.8",  # DNS tunneling-style long label
               udp(53001, 53, dns_query("aGVsbG8gd29ybGQgdGhpcyBpcyBleGZpbHRyYXRpb24.evil.example"))))
    with open(path, "wb") as f:
        f.write(struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1))
        for ts, fr in pk:
            f.write(struct.pack("<IIII", int(ts), int((ts % 1) * 1e6), len(fr), len(fr)) + fr)
    print(f"wrote {path} with {len(pk)} packets")


if __name__ == "__main__":
    main()

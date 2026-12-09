"""Pure-Python PCAP traffic analyzer (no dependencies).
Parses Ethernet/IPv4/TCP/UDP/ICMP/DNS, prints statistics and flags suspicious behaviour.
Usage: python traffic_analyzer.py capture.pcap [--json report.json]"""
import argparse
import json
import socket
import struct
from collections import Counter, defaultdict

PROTO = {1: "ICMP", 6: "TCP", 17: "UDP"}


def read_pcap(path):
    with open(path, "rb") as f:
        hdr = f.read(24)
        magic = struct.unpack("<I", hdr[:4])[0]
        if magic == 0xA1B2C3D4:
            end = "<"
        elif magic == 0xD4C3B2A1:
            end = ">"
        else:
            raise ValueError("Not a classic .pcap file (pcapng not supported)")
        linktype = struct.unpack(end + "I", hdr[20:24])[0]
        if linktype != 1:
            raise ValueError("Only Ethernet captures supported")
        while True:
            ph = f.read(16)
            if len(ph) < 16:
                return
            ts_s, ts_us, incl, _ = struct.unpack(end + "IIII", ph)
            yield ts_s + ts_us / 1e6, f.read(incl)


def parse_dns_name(data, off):
    labels = []
    while off < len(data):
        n = data[off]
        if n == 0:
            return ".".join(labels)
        if n & 0xC0 == 0xC0:  # compression pointer
            return ".".join(labels)
        labels.append(data[off + 1:off + 1 + n].decode(errors="replace"))
        off += n + 1
    return ".".join(labels)


def parse_packet(ts, raw):
    if len(raw) < 34 or struct.unpack("!H", raw[12:14])[0] != 0x0800:
        return None
    ip = raw[14:]
    ihl = (ip[0] & 0x0F) * 4
    proto = ip[9]
    pkt = {"ts": ts, "len": len(raw), "proto": PROTO.get(proto, str(proto)),
           "src": socket.inet_ntoa(ip[12:16]), "dst": socket.inet_ntoa(ip[16:20]),
           "sport": None, "dport": None, "flags": 0, "dns": None}
    l4 = ip[ihl:]
    if proto == 6 and len(l4) >= 14:
        pkt["sport"], pkt["dport"] = struct.unpack("!HH", l4[:4])
        pkt["flags"] = l4[13]
    elif proto == 17 and len(l4) >= 8:
        pkt["sport"], pkt["dport"] = struct.unpack("!HH", l4[:4])
        payload = l4[8:]
        if 53 in (pkt["sport"], pkt["dport"]) and len(payload) > 12:
            if not payload[2] & 0x80:  # query
                pkt["dns"] = parse_dns_name(payload, 12)
    return pkt


def analyze(path, scan_threshold=15, syn_threshold=100):
    protos, talkers, dports, dns = Counter(), Counter(), Counter(), Counter()
    bytes_by_src = Counter()
    syn_ports = defaultdict(set)
    syn_count = Counter()
    total, first, last = 0, None, None
    for ts, raw in read_pcap(path):
        p = parse_packet(ts, raw)
        if not p:
            continue
        total += 1
        first = first or ts
        last = ts
        protos[p["proto"]] += 1
        talkers[(p["src"], p["dst"])] += 1
        bytes_by_src[p["src"]] += p["len"]
        if p["dport"] is not None:
            dports[p["dport"]] += 1
        if p["dns"]:
            dns[p["dns"]] += 1
        if p["proto"] == "TCP" and p["flags"] & 0x12 == 0x02:  # SYN, no ACK
            syn_ports[(p["src"], p["dst"])].add(p["dport"])
            syn_count[p["src"]] += 1

    alerts = []
    for (src, dst), ports in syn_ports.items():
        if len(ports) >= scan_threshold:
            alerts.append(f"PORT SCAN: {src} probed {len(ports)} distinct ports on {dst}")
    for src, n in syn_count.items():
        if n >= syn_threshold:
            alerts.append(f"POSSIBLE SYN FLOOD: {src} sent {n} SYN packets")
    for name, n in dns.items():
        label = name.split(".")[0]
        if len(label) > 30:
            alerts.append(f"SUSPICIOUS DNS (long label, possible tunneling): {name[:60]}")

    return {
        "total_packets": total,
        "duration_sec": round((last - first), 3) if first else 0,
        "protocols": dict(protos),
        "top_talkers": [[f"{s} -> {d}", n] for (s, d), n in talkers.most_common(5)],
        "top_dest_ports": dports.most_common(5),
        "top_senders_by_bytes": bytes_by_src.most_common(5),
        "dns_queries": dns.most_common(10),
        "alerts": alerts,
    }


def print_report(r):
    print(f"Packets: {r['total_packets']}   Duration: {r['duration_sec']}s")
    print("\nProtocols:", r["protocols"])
    print("\nTop conversations:")
    for k, n in r["top_talkers"]:
        print(f"  {k:<40} {n} pkts")
    print("\nTop destination ports:", r["top_dest_ports"])
    print("\nTop senders (bytes):")
    for ip, b in r["top_senders_by_bytes"]:
        print(f"  {ip:<16} {b}")
    print("\nDNS queries:")
    for q, n in r["dns_queries"]:
        print(f"  {q} x{n}")
    print("\nALERTS:" if r["alerts"] else "\nNo alerts.")
    for a in r["alerts"]:
        print("  [!]", a)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("pcap")
    ap.add_argument("--json", help="write report to JSON file")
    a = ap.parse_args()
    rep = analyze(a.pcap)
    print_report(rep)
    if a.json:
        with open(a.json, "w") as f:
            json.dump(rep, f, indent=2)

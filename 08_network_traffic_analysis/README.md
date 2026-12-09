# Network Traffic Analysis

A dependency-free PCAP analyzer that parses Ethernet → IPv4 → TCP/UDP/ICMP → DNS and reports:
- protocol breakdown, top conversations, top destination ports, top senders by bytes
- DNS queries seen
- detections: **port scans**, **SYN floods**, **suspicious long DNS labels** (possible tunneling)

## Run
```
python make_sample_pcap.py            # creates sample.pcap
python traffic_analyzer.py sample.pcap --json report.json
```
Analyze your own captures (classic .pcap, from Wireshark/tcpdump) the same way. Only capture traffic on networks you own or are authorized to monitor.

## Ideas to extend
- IPv6 and pcapng support, or switch parsing to `scapy`
- HTTP/TLS SNI extraction, GeoIP lookup of external IPs
- Matplotlib charts of traffic over time

# 🛡️ Cybersecurity Internship Projects

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![Focus](https://img.shields.io/badge/focus-cybersecurity-red)
![Status](https://img.shields.io/badge/status-completed-success)

A collection of three hands-on cybersecurity projects completed during my internship at **[Company / Organization Name]** (**[Start Month Year] – [End Month Year]**). Together they cover the defensive side of security: **responding** to incidents, **protecting** data with cryptography, and **detecting** threats in network traffic.

All projects are written in pure Python using only the standard library, so there is nothing to install.

---

## 📑 Table of Contents

- [Projects at a Glance](#-projects-at-a-glance)
- [Repository Structure](#-repository-structure)
- [Getting Started](#-getting-started)
- [Project 1: Incident Response Playbook](#-project-1-incident-response-playbook)
- [Project 2: Cryptography Algorithms Implementation](#-project-2-cryptography-algorithms-implementation)
- [Project 3: Network Traffic Analysis](#-project-3-network-traffic-analysis)
- [Skills Demonstrated](#-skills-demonstrated)
- [Ethical Use & Disclaimer](#-ethical-use--disclaimer)
- [Author](#-author)

---

## 🗂️ Projects at a Glance

| # | Project | Difficulty | What it does | Folder |
|---|---------|------------|--------------|--------|
| 9 | **Incident Response Playbook** | Easy | NIST-based playbook with scenario runbooks and a CLI to track incidents | [`09_incident_response_playbook`](./09_incident_response_playbook) |
| 6 | **Cryptography Algorithms Implementation** | Easy–Medium | Classical ciphers, RSA, and Diffie-Hellman built from scratch | [`06_cryptography_algorithms`](./06_cryptography_algorithms) |
| 8 | **Network Traffic Analysis** | Easy–Medium | PCAP parser that detects port scans, SYN floods, and DNS tunneling | [`08_network_traffic_analysis`](./08_network_traffic_analysis) |

---

## 📁 Repository Structure

```
.
├── README.md
├── 09_incident_response_playbook/
│   ├── playbook.md            # Full incident response playbook
│   ├── ir_toolkit.py          # CLI: checklists, timeline, incident tracking
│   └── README.md
├── 06_cryptography_algorithms/
│   ├── crypto_algorithms.py   # Cipher, RSA, and DH implementations + demo
│   ├── test_crypto.py         # Unit tests
│   └── README.md
└── 08_network_traffic_analysis/
    ├── traffic_analyzer.py    # PCAP parser and threat detector
    ├── make_sample_pcap.py    # Generates a synthetic test capture
    └── README.md
```

---

## 🚀 Getting Started

**Requirements:** Python 3.8 or newer. No external packages.

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
python --version        # use python3 on macOS/Linux, or py on Windows
```

Then jump into any project folder and follow its quick-start below.

---

## 🚨 Project 1: Incident Response Playbook

A practical, ready-to-use playbook for handling security incidents, based on the **NIST SP 800-61** lifecycle (Preparation → Detection & Analysis → Containment, Eradication & Recovery → Post-Incident Activity).

**What's inside**
- Roles and responsibilities, plus a P1–P4 severity matrix with response targets
- Step-by-step runbooks for **phishing, ransomware, account compromise, data breach, and DDoS**
- Communication plan, evidence-handling checklist, and post-incident review questions
- `ir_toolkit.py`: a command-line tool to open incidents, log a timeline, and tick off scenario checklists

**Quick start**

```bash
cd 09_incident_response_playbook

python ir_toolkit.py checklist ransomware
python ir_toolkit.py new "Ransomware on FILE-SRV01" --type ransomware --severity P1
python ir_toolkit.py log <INCIDENT-ID> "Isolated FILE-SRV01 from network"
python ir_toolkit.py done <INCIDENT-ID> 1
python ir_toolkit.py show <INCIDENT-ID>
```

📖 Read the full playbook: [`playbook.md`](./09_incident_response_playbook/playbook.md)

---

## 🔐 Project 2: Cryptography Algorithms Implementation

Educational, from-scratch implementations that show how encryption actually works under the hood.

| Category | Algorithms |
|----------|-----------|
| Classical ciphers | Caesar (with brute-force attack), Vigenère, Rail Fence, repeating-key XOR |
| Public-key crypto | RSA with Miller-Rabin prime generation, extended Euclidean algorithm, SHA-256 signing and verification |
| Key exchange | Diffie-Hellman using the RFC 3526 2048-bit group |

**Quick start**

```bash
cd 06_cryptography_algorithms

python crypto_algorithms.py   # runs a demo of every algorithm
python test_crypto.py         # runs the unit tests (7 tests)
```

**Sample output**

```
== Caesar ==
Khoor, Zruog! -> Hello, World!
== RSA ==
signature valid: True | tampered: False
== Diffie-Hellman ==
shared secrets match: True
```

> ⚠️ These implementations are for learning only. Textbook RSA and classical ciphers are not secure. Use vetted libraries for real systems.

---

## 🌐 Project 3: Network Traffic Analysis

A dependency-free PCAP analyzer that parses packets by hand (**Ethernet → IPv4 → TCP/UDP/ICMP → DNS**) and surfaces suspicious behavior.

**Features**
- Protocol breakdown, top conversations, top destination ports, and top senders by bytes
- DNS query extraction
- Built-in detections:
  - 🔍 **Port scans**: one source probing many ports on a host
  - 🌊 **SYN floods**: abnormal volume of SYN packets
  - 🕳️ **DNS tunneling indicators**: unusually long DNS labels
- Optional JSON report export

**Quick start**

```bash
cd 08_network_traffic_analysis

python make_sample_pcap.py                         # creates sample.pcap
python traffic_analyzer.py sample.pcap             # prints the analysis
python traffic_analyzer.py sample.pcap --json report.json
```

**Sample output**

```
Packets: 165   Duration: 4.144s
Protocols: {'TCP': 160, 'UDP': 5}

ALERTS:
  [!] PORT SCAN: 10.0.0.99 probed 40 distinct ports on 192.168.1.10
  [!] SUSPICIOUS DNS (long label, possible tunneling): aGVsbG8gd29ybGQ...evil.example
```

You can also analyze your own classic `.pcap` captures from Wireshark or tcpdump.

---

## 🧠 Skills Demonstrated

- **Incident response:** NIST lifecycle, severity triage, containment and evidence handling, runbook writing
- **Cryptography:** modular arithmetic, primality testing, public-key systems, key exchange, digital signatures
- **Network security:** packet parsing, protocol analysis, anomaly and threat detection
- **Software practices:** clean Python, CLI design, unit testing, documentation

---

## ⚖️ Ethical Use & Disclaimer

These projects are for **education and defensive security purposes only**.

- Only capture or analyze network traffic on networks you **own or have explicit permission** to monitor.
- The cryptography code is **not production-grade**. Do not use it to protect real data.
- The author is not responsible for misuse of this material.

---

## 👤 Author

*MOHAMMAD DANISH*
[GH RAISONI COLLEGE OF ENGINEERING] · [DEGREE:B.TECH and YEAR:4TH YEAR]

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?logo=linkedin)](https://linkedin.com/in/<your-handle>)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?logo=github)](https://github.com/<your-username>)
[![Email]danishjmohammad@gmail.com)

⭐ If you found this useful, consider starring the repo!

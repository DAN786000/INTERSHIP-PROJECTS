<div align="center">

# 🛡️ Cybersecurity Internship Projects

**An NIST-based incident response playbook, cryptography built from scratch, and a network traffic analyzer. Pure Python, zero dependencies.**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen)
![License](https://img.shields.io/badge/license-MIT-blue)
![Focus](https://img.shields.io/badge/focus-defensive%20security-red)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-orange)

[Projects](#-projects) · [Quick Start](#-quick-start) · [Demo](#-demo) · [Roadmap](#-roadmap) · [Contributing](#-contributing) · [Security](#-security)

</div>

---

## 📖 About

This repository contains three hands-on cybersecurity projects completed during my internship at **[Company / Organization Name]** (**[Start Month Year] – [End Month Year]**).

Together they cover the defensive security lifecycle:

> **Respond** to incidents → **Protect** data with cryptography → **Detect** threats in network traffic

Everything is written in pure Python using only the standard library, so you can clone it and run it in seconds with nothing to install. The code is deliberately readable, which makes it a good learning resource.

---

## ✨ Highlights

- 🚨 **Incident response:** playbooks for 5 attack scenarios, a severity matrix, and a CLI to track incidents
- 🔐 **Cryptography:** 7 algorithms implemented from scratch, with unit tests
- 🌐 **Traffic analysis:** a hand-written PCAP parser that detects port scans, SYN floods and DNS tunneling
- 📦 **Zero dependencies:** the standard library only
- 🧪 **Tested:** unit tests and reproducible synthetic sample data
- 📚 **Well documented:** each project has its own README

---

## 🗂️ Projects

| # | Project | Level | What it does | Folder |
|---|---------|-------|--------------|--------|
| 9 | **Incident Response Playbook** | Easy | NIST-based playbook with scenario runbooks and an incident-tracking CLI | [`09_incident_response_playbook`](./09_incident_response_playbook) |
| 6 | **Cryptography Algorithms** | Easy–Medium | Classical ciphers, RSA and Diffie-Hellman built from scratch | [`06_cryptography_algorithms`](./06_cryptography_algorithms) |
| 8 | **Network Traffic Analysis** | Easy–Medium | PCAP parser that flags suspicious traffic | [`08_network_traffic_analysis`](./08_network_traffic_analysis) |

### 🚨 1. Incident Response Playbook
Based on **NIST SP 800-61** (Preparation → Detection & Analysis → Containment, Eradication & Recovery → Post-Incident Activity).

- Roles, P1–P4 severity matrix and response targets
- Runbooks: **phishing, ransomware, account compromise, data breach, DDoS**
- Communication plan, evidence-handling checklist, post-incident review
- `ir_toolkit.py` CLI: scenario checklists, timeline logging, incident tracking

📖 [Read the playbook](./09_incident_response_playbook/playbook.md)

### 🔐 2. Cryptography Algorithms Implementation

| Category | Algorithms |
|----------|-----------|
| Classical | Caesar (+ brute force), Vigenère, Rail Fence, repeating-key XOR |
| Public key | RSA with Miller-Rabin primes, extended Euclid, SHA-256 sign/verify |
| Key exchange | Diffie-Hellman (RFC 3526, 2048-bit group) |

> ⚠️ Educational only. Textbook RSA and classical ciphers are **not secure**.

### 🌐 3. Network Traffic Analysis
Parses **Ethernet → IPv4 → TCP/UDP/ICMP → DNS** by hand and reports:

- Protocol breakdown, top conversations, top ports, top senders
- DNS queries
- Detections: 🔍 **port scans** · 🌊 **SYN floods** · 🕳️ **DNS tunneling indicators**
- Optional JSON export

---

## 🚀 Quick Start

**Requirements:** Python 3.8+ (check with `python --version`; use `python3` on macOS/Linux or `py` on Windows).

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

| Project | Run it |
|---------|--------|
| Incident Response | `cd 09_incident_response_playbook && python ir_toolkit.py checklist ransomware` |
| Cryptography | `cd 06_cryptography_algorithms && python crypto_algorithms.py` |
| Traffic Analysis | `cd 08_network_traffic_analysis && python make_sample_pcap.py && python traffic_analyzer.py sample.pcap` |

---

## 🎬 Demo

<details>
<summary><b>🚨 Incident Response CLI</b></summary>

```bash
python ir_toolkit.py new "Ransomware on FILE-SRV01" --type ransomware --severity P1
python ir_toolkit.py log <INCIDENT-ID> "Isolated FILE-SRV01 from network"
python ir_toolkit.py done <INCIDENT-ID> 1
python ir_toolkit.py show <INCIDENT-ID>
```

```
# INC-20261209-124424: Ransomware on FILE-SRV01
Type: ransomware | Severity: P1 | Status: Open

## Timeline
- 2026-12-09 12:44:24 UTC  Incident opened
- 2026-12-09 12:44:25 UTC  Isolated FILE-SRV01 from network

## Checklist
1. [x] Isolate affected hosts from network (keep powered on)
2. [ ] Disable compromised accounts; block C2 indicators
3. [ ] Protect/isolate backups and file shares
```
</details>

<details>
<summary><b>🔐 Cryptography demo</b></summary>

```bash
python crypto_algorithms.py
python test_crypto.py        # 7 unit tests
```

```
== Caesar ==
Khoor, Zruog! -> Hello, World!
== Vigenere ==
Lxfopv ef rnhr -> Attack at dawn
== RSA ==
signature valid: True | tampered: False
== Diffie-Hellman ==
shared secrets match: True
```
</details>

<details>
<summary><b>🌐 Traffic analyzer output</b></summary>

```bash
python traffic_analyzer.py sample.pcap --json report.json
```

```
Packets: 165   Duration: 4.144s
Protocols: {'TCP': 160, 'UDP': 5}

Top conversations:
  192.168.1.10 -> 93.184.216.34            60 pkts
  10.0.0.99 -> 192.168.1.10                40 pkts

ALERTS:
  [!] PORT SCAN: 10.0.0.99 probed 40 distinct ports on 192.168.1.10
  [!] SUSPICIOUS DNS (long label, possible tunneling): aGVsbG8gd29ybGQ...evil.example
```
</details>

> 💡 *Tip: add screenshots or a short terminal GIF (for example recorded with [asciinema](https://asciinema.org) or [VHS](https://github.com/charmbracelet/vhs)) here to make the repo stand out.*

---

## 📁 Repository Structure

```
.
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
├── SPONSORS.md
├── LICENSE
├── .github/
│   ├── FUNDING.yml
│   └── pull_request_template.md
├── 09_incident_response_playbook/
│   ├── playbook.md
│   ├── ir_toolkit.py
│   └── README.md
├── 06_cryptography_algorithms/
│   ├── crypto_algorithms.py
│   ├── test_crypto.py
│   └── README.md
└── 08_network_traffic_analysis/
    ├── traffic_analyzer.py
    ├── make_sample_pcap.py
    └── README.md
```

---

## 🧠 Skills Demonstrated

| Area | Skills |
|------|--------|
| **Incident response** | NIST lifecycle, severity triage, containment, evidence handling, runbook writing |
| **Cryptography** | Modular arithmetic, primality testing, public-key systems, key exchange, digital signatures |
| **Network security** | Binary protocol parsing, traffic analysis, anomaly and threat detection |
| **Engineering** | Clean Python, CLI design, unit testing, documentation, open-source workflow |

---

## 🗺️ Roadmap

- [ ] **Crypto:** AES-128 implementation, OAEP padding for RSA, Vigenère frequency-analysis attack
- [ ] **Traffic analysis:** IPv6 + pcapng support, HTTP/TLS SNI extraction, traffic charts
- [ ] **Incident response:** insider-threat and supply-chain scenarios, Markdown/HTML report export
- [ ] **DevOps:** GitHub Actions CI to run tests on every pull request

Have an idea? [Open an issue](../../issues).

---

## ❓ FAQ

<details>
<summary><b>Can I use the cryptography code to protect real data?</b></summary>
No. It is for learning only. Use vetted libraries like <code>cryptography</code> or libsodium for real systems.
</details>

<details>
<summary><b>Can I analyze my own network captures?</b></summary>
Yes, if they are classic <code>.pcap</code> files (Ethernet, IPv4) and you own or are authorized to monitor the network. pcapng is not supported yet.
</details>

<details>
<summary><b>Why no external libraries?</b></summary>
To keep setup trivial and to show how the algorithms and protocols work under the hood instead of hiding them behind a library.
</details>

<details>
<summary><b>I'm getting "python is not recognized".</b></summary>
Try <code>python3</code> or <code>py</code>, or install Python from <a href="https://python.org">python.org</a> and tick <i>Add Python to PATH</i> during setup.
</details>

---

## 🤝 Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](./CONTRIBUTING.md) first, then fork, branch, and open a pull request using the provided [template](./.github/pull_request_template.md).

## 🔒 Security

Found a vulnerability? Please **don't** open a public issue. Follow the private reporting steps in [SECURITY.md](./SECURITY.md).

## ⚖️ Ethical Use

These projects are for **education and defensive security only**.

- Only capture or analyze traffic on networks you **own or are explicitly authorized** to monitor.
- Never use this code to attack or gain unauthorized access to any system.

## 💖 Support This Project

If this helped you learn, a ⭐ star or a share means a lot. You can also [sponsor the project](./SPONSORS.md).

[![Sponsor](https://img.shields.io/badge/Sponsor-❤-ea4aaa?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/your-github-username)

---

## 📚 References

- [NIST SP 800-61 Rev. 2: Computer Security Incident Handling Guide](https://csrc.nist.gov/publications/detail/sp/800-61/rev-2/final)
- [RFC 3526: MODP Diffie-Hellman Groups for IKE](https://datatracker.ietf.org/doc/html/rfc3526)
- [RFC 8017: PKCS #1 (RSA Cryptography Specifications)](https://datatracker.ietf.org/doc/html/rfc8017)
- [Libpcap file format](https://wiki.wireshark.org/Development/LibpcapFileFormat)

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](./LICENSE) for details.

## 👤 Author

**[Your Full Name]**
[Your College / University] · [Your Degree and Year]

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?logo=linkedin)](https://linkedin.com/in/<your-handle>)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?logo=github)](https://github.com/<your-username>)
[![Email](https://img.shields.io/badge/Email-Contact-D14836?logo=gmail&logoColor=white)](mailto:your.email@example.com)

<div align="center">

⭐ **If you found this useful, please star the repo!** ⭐

</div>

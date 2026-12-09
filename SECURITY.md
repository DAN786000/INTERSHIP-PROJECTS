# Security Policy

Thank you for helping keep this project and its users safe. This document explains which versions are supported, how to report a vulnerability, and what to expect after you do.

---

## 📑 Table of Contents

- [Scope](#-scope)
- [Supported Versions](#-supported-versions)
- [Reporting a Vulnerability](#-reporting-a-vulnerability)
- [What to Include in Your Report](#-what-to-include-in-your-report)
- [What to Expect](#-what-to-expect)
- [Coordinated Disclosure](#-coordinated-disclosure)
- [Out of Scope](#-out-of-scope)
- [Known Limitations (By Design)](#-known-limitations-by-design)
- [Safe Use and Ethics](#-safe-use-and-ethics)
- [Safe Harbor](#-safe-harbor)

---

## 🎯 Scope

This repository contains educational, defensive-security projects written in Python:

| Project | Folder | Typical risk area |
|---------|--------|-------------------|
| Incident Response Playbook | `09_incident_response_playbook` | Unsafe file handling in the CLI (`ir_toolkit.py`) |
| Cryptography Algorithms Implementation | `06_cryptography_algorithms` | Logic or implementation flaws in the algorithms |
| Network Traffic Analysis | `08_network_traffic_analysis` | Crashes, hangs, or unsafe behavior when parsing malformed `.pcap` files |

Reports are welcome for issues such as:

- A malformed or malicious `.pcap` file that crashes the analyzer, causes excessive memory or CPU use, or triggers unexpected behavior
- Path traversal, unsafe file writes, or injection issues in `ir_toolkit.py`
- A real bug in a cryptographic implementation that goes beyond the documented limitations below (for example, incorrect modular arithmetic or a broken signature check)
- Secrets, credentials, or personal data accidentally committed to the repository
- Vulnerabilities in the repository's configuration, such as workflows or dependencies

---

## 🛡️ Supported Versions

This is a small portfolio project without formal releases. Only the latest code on the default branch receives fixes.

| Version | Supported |
|---------|-----------|
| `main` (latest) | ✅ Yes |
| Older commits and forks | ❌ No |

Please confirm the issue exists on the latest `main` before reporting.

---

## 📬 Reporting a Vulnerability

**Please do not report security vulnerabilities through public GitHub issues, discussions, or pull requests.**

Use one of these private channels:

1. **GitHub Private Vulnerability Reporting (preferred):**
   Go to the repository's **Security** tab, click **Report a vulnerability**, and fill in the form.
   *(Maintainer note: enable this under Settings → Code security → Private vulnerability reporting.)*

2. **Email:**
   Send details to **[your.email@example.com]** with the subject line `SECURITY: <short summary>`.

If you are unsure whether something is a security issue, report it privately anyway. It is better to be safe.

---

## 📝 What to Include in Your Report

A good report helps us fix the problem quickly. Please include:

- **Affected project and file** (for example, `traffic_analyzer.py`, function `parse_packet`)
- **A clear description** of the vulnerability and its potential impact
- **Steps to reproduce**, ideally with a minimal proof of concept
- **Sample input**, such as a small malformed file. Use **synthetic data only**, never real captured traffic.
- **Your environment:** Python version and operating system
- **Suggested fix**, if you have one (optional)

Please do not include real credentials, personal data, or other people's network traffic in your report.

---

## ⏱️ What to Expect

This project is maintained by one person, so timelines are best-effort targets:

| Stage | Target |
|-------|--------|
| Acknowledgement of your report | Within **3 business days** |
| Initial assessment and severity | Within **7 days** |
| Fix or mitigation for valid issues | Within **30 days**, depending on complexity |
| Public disclosure | After a fix is available (see below) |

You will receive updates as the issue progresses. If a report is declined, you'll get an explanation. Reporters are credited in the release notes or commit message unless they prefer to stay anonymous.

---

## 🤝 Coordinated Disclosure

We follow responsible, coordinated disclosure:

1. You report the issue privately.
2. We confirm, investigate, and develop a fix.
3. We release the fix and, where appropriate, publish a security advisory.
4. You may then discuss the issue publicly.

Please give us a reasonable amount of time (**up to 90 days**) to fix the issue before sharing details publicly.

---

## 🚫 Out of Scope

The following are generally **not** considered vulnerabilities for this repository:

- Social engineering, phishing, or physical attacks against the maintainer
- Denial-of-service from deliberately huge inputs on a single local script, unless it shows an unexpected flaw such as an infinite loop on a tiny file
- Issues in Python itself or in third-party tools you used to test (report those upstream)
- Theoretical weaknesses that are already documented in [Known Limitations](#-known-limitations-by-design)
- Automated scanner output with no demonstrated impact
- Missing security headers or features that don't apply to a command-line project

---

## ⚠️ Known Limitations (By Design)

The cryptography project is for **learning only**. The following are intentional, documented simplifications, **not vulnerabilities**:

- **Textbook RSA** has no padding (no OAEP or PSS), so it is deterministic and malleable
- **Small default key sizes** (such as 512-bit RSA) are used for speed in demos
- **Classical ciphers** (Caesar, Vigenère, Rail Fence, XOR) are trivially breakable
- **No constant-time operations**, so the code is vulnerable to timing side channels
- **No authenticated encryption or secure key storage**

**Do not use this code to protect real data.** For real systems, use vetted libraries such as `cryptography` or libsodium.

---

## 🧭 Safe Use and Ethics

These tools are for **education and defensive security**.

- Only capture or analyze network traffic on networks you **own or are explicitly authorized** to monitor.
- Only test the tools with **synthetic or authorized data**.
- Do not use anything in this repository to attack, disrupt, or gain unauthorized access to any system.

---

## ⚖️ Safe Harbor

If you act in good faith and follow this policy, we consider your research authorized. We will not pursue legal action against you for:

- Testing the code in this repository on your own machine
- Reporting issues privately and giving us reasonable time to respond
- Avoiding privacy violations, data destruction, and service disruption

Please do not test against systems you don't own, and do not access or modify anyone else's data.

---

*Last updated: December 2026*

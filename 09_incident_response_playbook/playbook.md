# Incident Response Playbook

Based on the NIST SP 800-61 lifecycle: **Preparation → Detection & Analysis → Containment, Eradication & Recovery → Post-Incident Activity.**

## 1. Roles
| Role | Responsibility |
|---|---|
| Incident Commander | Owns the incident, makes decisions, runs the timeline |
| Security Analyst | Triage, log analysis, evidence collection |
| IT/System Admin | Executes containment and recovery actions |
| Communications Lead | Internal updates, customers, regulators, media |
| Legal/HR | Breach-notification duties, employee-related cases |

## 2. Severity Levels
| Level | Definition | Response target |
|---|---|---|
| P1 Critical | Active data breach, ransomware, outage of critical systems | Immediate, 24x7 |
| P2 High | Confirmed malware/compromised account, limited spread | < 1 hour |
| P3 Medium | Suspicious activity, single-host issue, phishing reported | < 4 hours |
| P4 Low | Policy violation, failed attack, informational | Next business day |

## 3. General Workflow
1. **Detect & report** – alert, user report, or threat intel. Open a ticket and record time (UTC).
2. **Triage** – confirm true positive, assign severity, name an Incident Commander.
3. **Contain** – short-term (isolate host, disable account, block IOC) then long-term (segmentation, temp fixes).
4. **Preserve evidence** – memory/disk images, logs, hashes; maintain chain of custody. Collect *before* wiping.
5. **Eradicate** – remove malware/persistence, patch the root cause, reset credentials.
6. **Recover** – restore from clean backups, monitor closely, return to service in stages.
7. **Lessons learned** – blameless review within 5 business days; update this playbook.

## 4. Scenario Playbooks

### 4.1 Phishing
- **Detect:** user report, email gateway alert, credential-harvesting URL click.
- **Analyze:** pull headers; extract sender, URLs, attachments; detonate in a sandbox; find all recipients.
- **Contain:** purge the email from all mailboxes; block sender/domain/URL; if clicked, reset password, revoke sessions/tokens, check MFA devices and mailbox forwarding rules.
- **Eradicate/Recover:** scan endpoints that opened attachments; confirm no new inbox rules/OAuth grants.
- **Follow-up:** targeted awareness training; add detection rule.

### 4.2 Malware / Ransomware
- **Detect:** EDR alert, mass file renames, ransom note, unusual outbound traffic.
- **Contain:** isolate host from network *without powering off* (preserve memory); disable affected accounts; block C2 IPs/domains; isolate file shares and backups.
- **Analyze:** identify strain, patient zero, initial access vector, lateral movement, data exfiltration.
- **Eradicate:** rebuild affected systems from known-good images; reset all potentially exposed credentials (incl. service accounts).
- **Recover:** restore from offline/immutable backups after verifying they are clean; staged reconnection.
- **Decision points:** engage legal, cyber insurer and law enforcement; assess breach-notification obligations.

### 4.3 Unauthorized Access / Compromised Account
- **Detect:** impossible-travel logins, MFA fatigue prompts, new admin accounts, odd privilege use.
- **Contain:** disable account, kill sessions, rotate keys/secrets, restrict source IPs.
- **Analyze:** review auth logs for timeline, accessed resources, data downloaded, persistence (new keys, scheduled tasks).
- **Recover:** re-enroll MFA, enforce least privilege, add conditional-access policies.

### 4.4 Data Breach / Exfiltration
- **Detect:** DLP alert, large outbound transfers, third-party notification, dark-web leak.
- **Contain:** cut exfil path, revoke access, secure exposed storage (public buckets, DBs).
- **Analyze:** determine what data (PII/PHI/financial), how many records, whose, and when.
- **Notify:** Legal decides on regulator/customer notification and deadlines (e.g. GDPR 72 hours, India's DPDP Act, sector rules).

### 4.5 DDoS
- **Detect:** traffic spikes, service latency/outage.
- **Contain:** enable upstream scrubbing/CDN, rate-limit, geo/ASN blocks, contact ISP.
- **Recover:** scale capacity, review architecture for single points of failure.

## 5. Communication Plan
- Internal updates at fixed intervals (e.g. every 30–60 min for P1).
- Single source of truth: incident channel + ticket.
- External statements only via Communications Lead after Legal approval.

## 6. Evidence Handling Checklist
- [ ] Record who collected what, when, from where (UTC)
- [ ] Hash (SHA-256) every artifact
- [ ] Store in a restricted, write-once location
- [ ] Keep a chain-of-custody log

## 7. Post-Incident Review Questions
1. What happened and when (full timeline)?
2. How was it detected, and could it be detected sooner?
3. What worked / what didn't in the response?
4. Root cause and contributing factors?
5. Action items with owners and due dates.

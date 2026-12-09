"""Incident response helper: generate scenario checklists and incident reports.
Usage:
  python ir_toolkit.py checklist phishing
  python ir_toolkit.py new "Ransomware on FILE-SRV01" --type ransomware --severity P1
  python ir_toolkit.py log INC-20240101-120000 "Isolated host FILE-SRV01"
  python ir_toolkit.py show INC-20240101-120000
Incidents are stored as JSON in ./incidents/"""
import argparse
import json
import os
from datetime import datetime, timezone

CHECKLISTS = {
    "phishing": ["Obtain full email headers and original message",
                 "Extract and detonate URLs/attachments in a sandbox",
                 "Identify all recipients and who clicked/opened",
                 "Purge email from all mailboxes; block sender/domain/URL",
                 "Reset passwords and revoke sessions for affected users",
                 "Check mailbox forwarding rules and OAuth app grants",
                 "Scan endpoints that opened attachments",
                 "Notify users; schedule awareness training"],
    "ransomware": ["Isolate affected hosts from network (keep powered on)",
                   "Disable compromised accounts; block C2 indicators",
                   "Protect/isolate backups and file shares",
                   "Capture memory and disk images; hash evidence",
                   "Identify strain, patient zero and initial access vector",
                   "Engage legal, insurer and law enforcement as needed",
                   "Rebuild systems; reset all potentially exposed credentials",
                   "Restore from verified clean backups in stages",
                   "Run lessons-learned review"],
    "account-compromise": ["Disable account and kill active sessions",
                           "Rotate passwords, API keys and secrets",
                           "Review auth logs for timeline and accessed resources",
                           "Check for persistence (new keys, rules, scheduled tasks)",
                           "Re-enroll MFA; apply conditional access",
                           "Document findings and notify stakeholders"],
    "data-breach": ["Stop the exfiltration path; secure exposed storage",
                    "Determine data types, record counts and affected people",
                    "Preserve logs and evidence",
                    "Brief Legal on notification obligations and deadlines",
                    "Prepare customer/regulator communications",
                    "Remediate root cause; monitor for data misuse"],
    "ddos": ["Confirm attack vs. legitimate traffic surge",
             "Enable CDN / upstream scrubbing; contact ISP",
             "Apply rate limits and targeted blocks",
             "Scale capacity; monitor service health",
             "Review architecture for single points of failure"],
}
DIR = "incidents"


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def path(iid):
    return os.path.join(DIR, iid + ".json")


def load(iid):
    with open(path(iid)) as f:
        return json.load(f)


def save(inc):
    os.makedirs(DIR, exist_ok=True)
    with open(path(inc["id"]), "w") as f:
        json.dump(inc, f, indent=2)


def cmd_new(a):
    iid = "INC-" + datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    inc = {"id": iid, "title": a.title, "type": a.type, "severity": a.severity,
           "opened": now(), "status": "Open",
           "timeline": [{"time": now(), "entry": "Incident opened"}],
           "checklist": [{"task": t, "done": False} for t in CHECKLISTS.get(a.type, [])]}
    save(inc)
    print("Created", iid)


def cmd_log(a):
    inc = load(a.id)
    inc["timeline"].append({"time": now(), "entry": a.entry})
    save(inc)
    print("Logged.")


def cmd_done(a):
    inc = load(a.id)
    inc["checklist"][a.index - 1]["done"] = True
    save(inc)
    print("Marked done.")


def cmd_show(a):
    inc = load(a.id)
    print(f"# {inc['id']}: {inc['title']}\nType: {inc['type']} | Severity: {inc['severity']} | Status: {inc['status']}\n")
    print("## Timeline")
    for t in inc["timeline"]:
        print(f"- {t['time']}  {t['entry']}")
    print("\n## Checklist")
    for i, c in enumerate(inc["checklist"], 1):
        print(f"{i}. [{'x' if c['done'] else ' '}] {c['task']}")


def cmd_checklist(a):
    for i, t in enumerate(CHECKLISTS[a.type], 1):
        print(f"{i}. [ ] {t}")


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("new"); p.add_argument("title")
    p.add_argument("--type", choices=CHECKLISTS, default="phishing")
    p.add_argument("--severity", choices=["P1", "P2", "P3", "P4"], default="P3")
    p.set_defaults(f=cmd_new)
    p = sp.add_parser("log"); p.add_argument("id"); p.add_argument("entry"); p.set_defaults(f=cmd_log)
    p = sp.add_parser("done"); p.add_argument("id"); p.add_argument("index", type=int); p.set_defaults(f=cmd_done)
    p = sp.add_parser("show"); p.add_argument("id"); p.set_defaults(f=cmd_show)
    p = sp.add_parser("checklist"); p.add_argument("type", choices=CHECKLISTS); p.set_defaults(f=cmd_checklist)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()

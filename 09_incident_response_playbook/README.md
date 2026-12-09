# Incident Response Playbook

- `playbook.md` – full playbook: roles, severity matrix, NIST-based workflow, scenario runbooks
  (phishing, ransomware, account compromise, data breach, DDoS), communication plan, evidence checklist.
- `ir_toolkit.py` – small CLI to run an incident: scenario checklists, timeline logging, status view.

## Quick demo
```
python ir_toolkit.py checklist ransomware
python ir_toolkit.py new "Ransomware on FILE-SRV01" --type ransomware --severity P1
python ir_toolkit.py log <INCIDENT-ID> "Isolated FILE-SRV01 from network"
python ir_toolkit.py done <INCIDENT-ID> 1
python ir_toolkit.py show <INCIDENT-ID>
```

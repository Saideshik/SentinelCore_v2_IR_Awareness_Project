# SentinelCore v2 — Advanced Incident Response & Threat Awareness Framework

**Purpose:** A portfolio-ready, enterprise-style project that demonstrates end-to-end **detection → analysis → automated response → awareness** for phishing, credential misuse, and insider-risk scenarios, aligned to **NIST 800-61** and **MITRE ATT&CK**.

> This repository is designed to be uploaded as-is. You can implement each module later. Placeholders, sample data, and templates are included.

## 🔭 Scope
- **Telemetry:** Sysmon (Windows), Zeek/Suricata (Linux)
- **SIEM:** Splunk/Wazuh/Elastic (queries & rules provided)
- **Threat Intel:** VirusTotal enrichment (script)
- **Automation:** AWS Lambda + EventBridge + SNS (skeleton)
- **Awareness:** GoPhish templates, training email, poster
- **Dashboards:** Grafana JSON (KPI awareness & incidents)

## 🧱 Structure
```
src/
  automation/                # Lambda skeleton + sample event
  detection/
    splunk/
      detections/            # SPL saved searches
      dashboards/            # JSON panel
    wazuh/                   # Local rules/decoders
  intel/                     # VirusTotal enrichment script
  awareness/
    gophish/                 # Campaign & landing page templates
    posters/                 # Poster placeholder
    training/                # Email & playbook
  simulation/                # Atomic/Caldera guides
data/
  samples/                   # Sample logs & IOC CSV
docs/
  compliance/                # NIST/ISO/CIS mappings
dashboards/
  grafana/                   # Awareness KPI dashboard (JSON)
scripts/
  setup/                     # Install/how-to guides
```

## 🧪 Quick Start
1. Pick a SIEM (Splunk or Wazuh) and import the queries from `src/detection`.  
2. Run a phishing simulation using GoPhish templates in `src/awareness/gophish`.  
3. Use `src/intel/vt_enrich.py` to tag IOCs with VT scores (add your API key).  
4. Wire up the AWS automation skeleton in `src/automation` (optional).  
5. Track metrics with the Grafana dashboard JSON in `dashboards/grafana`.

## 🧭 Framework Alignment
- **NIST 800-61:** Preparation, Detection & Analysis, Containment, Eradication & Recovery, Post-Incident Activity.
- **MITRE ATT&CK:** T1566 (Phishing), T1078 (Valid Accounts), T1204 (User Execution), T1041 (Exfiltration).

## 📄 License
MIT — see `LICENSE`.

# Install Zeek & Suricata (Ubuntu)
sudo apt update && sudo apt install -y zeek suricata
# Configure interfaces in /etc/zeek/node.cfg and /etc/suricata/suricata.yaml
# Point JSON logs to SIEM via Filebeat/Logstash or Splunk UF.

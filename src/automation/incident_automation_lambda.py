import os
import json
import datetime

# Placeholder Lambda for automated incident notifications / quarantine.
# Wire this to EventBridge or your SIEM webhook. Replace stubs with real logic.

SNS_TOPIC_ARN = os.getenv("SNS_TOPIC_ARN", "arn:aws:sns:REGION:ACCT:incident-alerts")

def handler(event, context):
    """Lambda entry point.

    Expected event (example): see sample_event.json

    Actions (stubs):

      - Parse alert payload

      - If severity >= threshold: notify + isolate/quarantine

      - Write evidence to S3 (optional)

    """
    ts = datetime.datetime.utcnow().isoformat() + "Z"
    alert = event.get("alert", {})
    findings = {
        "time": ts,
        "source": event.get("source", "splunk/webhook"),
        "host": alert.get("host"),
        "user": alert.get("user"),
        "severity": alert.get("severity", "medium"),
        "ioc": alert.get("ioc", []),
        "action": "notify-only"  # change to 'quarantine' when wired
    }
    print(json.dumps(findings, indent=2))
    # TODO: publish to SNS, call SSM/EDR for host isolation, write to S3
    return {"statusCode": 200, "body": json.dumps({"ok": True, "findings": findings})}

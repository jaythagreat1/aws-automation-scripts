import boto3
import time
import base64

def generate_credential_report(output_csv="credential_report.csv"):
    iam = boto3.client("iam")
    # Request a credential report generation
    iam.generate_credential_report()
    # Poll for availability
    for attempt in range(10):
        resp = iam.get_credential_report()
        if resp.get("State") == "COMPLETE":
            report = base64.b64decode(resp["Content"]).decode("utf-8")
            with open(output_csv, "w", newline='') as f:
                f.write(report)
            print(f"Wrote credential report to {output_csv}")
            return
        time.sleep(2)
    raise RuntimeError("Credential report not ready after polling")

if __name__ == "__main__":
    generate_credential_report()

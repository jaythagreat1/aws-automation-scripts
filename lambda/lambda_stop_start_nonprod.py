import boto3

def lambda_handler(event, context):
    ec2 = boto3.client("ec2")
    action = event.get("action", "stop")
    # Describe instances
    resp = ec2.describe_instances()
    non_prod = []
    for r in resp.get("Reservations", []):
        for i in r.get("Instances", []):
            tags = {t["Key"]: t["Value"] for t in i.get("Tags", [])}
            env = tags.get("Environment", "").lower()
            if env != "prod":
                non_prod.append(i["InstanceId"])
    if not non_prod:
        return {"status": "ok", "message": "No non-production instances found"}
    if action == "stop":
        ec2.stop_instances(InstanceIds=non_prod)
        return {"status": "success", "message": f"Stopped {non_prod}"}
    elif action == "start":
        ec2.start_instances(InstanceIds=non_prod)
        return {"status": "success", "message": f"Started {non_prod}"}
    else:
        return {"status": "error", "message": "Invalid action, use 'start' or 'stop'"}

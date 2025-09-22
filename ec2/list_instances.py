import boto3

def list_instances():
    ec2 = boto3.client("ec2")
    reservations = ec2.describe_instances().get("Reservations", [])
    for r in reservations:
        for i in r.get("Instances", []):
            iid = i.get("InstanceId")
            state = i.get("State", {}).get("Name")
            name = next((t["Value"] for t in i.get("Tags", []) if t["Key"] == "Name"), "")
            print(f"{iid}\t{state}\t{name}")

if __name__ == "__main__":
    list_instances()

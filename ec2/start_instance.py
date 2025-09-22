import boto3
import sys

def start_instance(instance_id):
    ec2 = boto3.client("ec2")
    ec2.start_instances(InstanceIds=[instance_id])
    print(f"Requested start for {instance_id}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python start_instance.py <instance-id>")
    else:
        start_instance(sys.argv[1])

import boto3
import sys

def stop_instance(instance_id):
    ec2 = boto3.client("ec2")
    ec2.stop_instances(InstanceIds=[instance_id])
    print(f"Requested stop for {instance_id}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python stop_instance.py <instance-id>")
    else:
        stop_instance(sys.argv[1])

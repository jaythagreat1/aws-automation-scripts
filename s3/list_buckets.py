import boto3

def list_buckets():
    s3 = boto3.client("s3")
    for b in s3.list_buckets().get("Buckets", []):
        print(b["Name"])

if __name__ == "__main__":
    list_buckets()

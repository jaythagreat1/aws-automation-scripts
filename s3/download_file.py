import boto3
import sys

def download_file(bucket, object_name, file_name):
    s3 = boto3.client("s3")
    s3.download_file(bucket, object_name, file_name)
    print(f"Downloaded s3://{bucket}/{object_name} to {file_name}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python download_file.py <bucket> <object_name> <file_name>")
    else:
        download_file(sys.argv[1], sys.argv[2], sys.argv[3])

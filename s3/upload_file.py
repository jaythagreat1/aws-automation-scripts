import boto3
import sys

def upload_file(bucket, file_name, object_name=None):
    s3 = boto3.client("s3")
    if object_name is None:
        object_name = file_name
    s3.upload_file(file_name, bucket, object_name)
    print(f"Uploaded {file_name} to s3://{bucket}/{object_name}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python upload_file.py <bucket> <file_path> [object_name]")
    else:
        upload_file(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)

import boto3
import sys

def set_lifecycle_delete_after_days(bucket_name, days=30):
    s3 = boto3.client("s3")
    rule = {
        "Rules": [
            {
                "ID": "AutoDeleteOlderThanDays",
                "Status": "Enabled",
                "Filter": {"Prefix": ""},
                "Expiration": {"Days": days},
                "NoncurrentVersionExpiration": {"NoncurrentDays": days}
            }
        ]
    }
    s3.put_bucket_lifecycle_configuration(
        Bucket=bucket_name,
        LifecycleConfiguration=rule
    )
    print(f"Lifecycle set on {bucket_name} to delete objects after {days} days")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python s3_lifecycle_policy.py <bucket-name> [days]")
    else:
        bucket = sys.argv[1]
        days = int(sys.argv[2]) if len(sys.argv) > 2 else 30
        set_lifecycle_delete_after_days(bucket, days)

import boto3
import sys

def create_cpu_alarm(instance_id, sns_topic_arn=None, threshold=70.0):
    cw = boto3.client("cloudwatch")
    alarm_name = f"HighCPU_{instance_id}"
    cw.put_metric_alarm(
        AlarmName=alarm_name,
        ComparisonOperator="GreaterThanThreshold",
        EvaluationPeriods=2,
        MetricName="CPUUtilization",
        Namespace="AWS/EC2",
        Period=300,
        Statistic="Average",
        Threshold=threshold,
        ActionsEnabled=bool(sns_topic_arn),
        AlarmActions=[sns_topic_arn] if sns_topic_arn else [],
        Dimensions=[{"Name": "InstanceId", "Value": instance_id}],
        TreatMissingData="missing"
    )
    print(f"Created alarm {alarm_name} for {instance_id}, threshold {threshold}%")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python cloudwatch_cpu_alert.py <instance-id> [sns-topic-arn] [threshold]")
    else:
        iid = sys.argv[1]
        sns = sys.argv[2] if len(sys.argv) > 2 else None
        thr = float(sys.argv[3]) if len(sys.argv) > 3 else 70.0
        create_cpu_alarm(iid, sns, thr)

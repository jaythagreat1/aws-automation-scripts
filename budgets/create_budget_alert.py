import boto3
import sys
from botocore.exceptions import ClientError

def create_cost_budget(budget_name, amount, alert_percentage, email):
    sts = boto3.client("sts")
    account_id = sts.get_caller_identity()["Account"]
    budgets = boto3.client("budgets")

    budget = {
        "BudgetName": budget_name,
        "BudgetLimit": {"Amount": str(amount), "Unit": "USD"},
        "TimeUnit": "MONTHLY",
        "BudgetType": "COST"
    }

    notification = {
        "Notification": {
            "NotificationType": "ACTUAL",
            "ComparisonOperator": "GREATER_THAN",
            "Threshold": float(alert_percentage),
            "ThresholdType": "PERCENTAGE"
        },
        "Subscribers": [
            {"SubscriptionType": "EMAIL", "Address": email}
        ]
    }

    try:
        budgets.create_budget(
            AccountId=account_id,
            Budget=budget,
            NotificationsWithSubscribers=[notification]
        )
        print(f"Budget '{budget_name}' created: ${amount} with alert at {alert_percentage}% to {email}")
    except ClientError as e:
        print("Error creating budget:", e)

if __name__ == "__main__":
    if len(sys.argv) < 5:
        print("Usage: python create_budget_alert.py <budget_name> <amount_usd> <alert_percentage> <email>")
    else:
        create_cost_budget(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])

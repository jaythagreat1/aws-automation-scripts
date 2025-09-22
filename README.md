# AWS Daily Automation Scripts with Python 🚀

Practical, minimal AWS automation scripts for daily Cloud Engineer / Solutions Architect tasks.
All scripts use Python + boto3.

![CI](https://github.com/<YOUR_USERNAME>/aws-automation-scripts/actions/workflows/ci.yml/badge.svg)

## Contents
- EC2: list / start / stop instances
- S3: list / upload / download / lifecycle policy
- IAM: generate credential report (CSV)
- CloudWatch: CPU alarm creator
- Budgets: create monthly cost budget and email alert
- Lambda (demo): stop/start non-prod instances

## Quickstart
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Configure AWS credentials:
   ```bash
   aws configure
   ```
3. Run a script:
   ```bash
   python ec2/list_instances.py
   ```

## CI/CD
This repo includes a GitHub Actions workflow `.github/workflows/ci.yml` that:
- Runs lint (flake8) and tests
- Optionally deploys the demo Lambda and creates an EventBridge schedule when you add AWS secrets in your repository settings.

## Notes
- Scripts are demo/utility-level — adapt IAM roles/permissions to your environment.
- The Lambda demo can be deployed via AWS Console or CI/CD. Attach the minimal IAM policy shown in the `lambda/` folder.

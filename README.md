# CloudSentinel-AWS-Security
AWS cloud security, threat detection, and automated incident response using Python and serverless architecture.
# CloudSentinel — AWS Cloud Security Lab

A hands-on AWS project focused on cloud security,
threat detection, and automated incident response.

## What I Built

- Configured IAM, MFA, and least-privilege permissions.
- Built a VPC with public and private subnets.
- Deployed and hardened a private Ubuntu EC2 instance.
- Configured secure SSH access.
- Implemented CloudTrail auditing and S3 log storage.
- Investigated simulated GuardDuty threats.
- Configured EventBridge and Lambda integration.
- Built Python automation for controlled EC2 quarantine.
- Configured CloudWatch monitoring and SNS email alerts.

## Architecture

![CloudSentinel Architecture](CloudSentinel-Architecture.png)

## Testing & Results

- Verified private SSH access.
- Successfully tested manual quarantine and recovery.
- Passed dry-run authorization testing.
- Rejected unauthorized instance targets.
- Successfully performed approved automated EC2 quarantine.
- Verified email notifications and restored server access.

## Skills

- AWS Cloud Security
- IAM and Network Security
- Python and boto3
- Linux Administration
- Threat Detection
- Incident Response
- Security Automation

## Lab Scope

All threats were simulated. Live quarantine was limited
to approved lab tests, with manual recovery.

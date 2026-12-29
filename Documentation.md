# CloudSentinel - Project Screenshots

## AWS Infrastructure and Network Security

### 01. IAM Administrator Group
Created an IAM group to manage administrative permissions.

![IAM](Screenshots/01-IAM-Administrator-Group.png)

### 02. Virtual Private Cloud
Created a dedicated VPC for CloudSentinel.

![VPC](screenshots/screenshots/02-VPC.png)

### 03. Public and Private Subnets
Separated public and private network resources.

![Subnets](Screenshots/03-Public-Private-Subnets.png)

### 04. Internet Gateway
Attached an internet gateway to the VPC.

![Internet Gateway](Screenshots/04-Internet-Gateway.png)

### 05. Public Route Table
Configured internet routing for the public subnet.

![Public Route Table](Screenshots/05-Public-Route-Table.png)

### 06. Public Subnet Association
Associated the public subnet with its route table.

![Subnet Association](Screenshots/06-Public-Subnet-Association.png)

### 07. Private Route Table
Configured a separate route table for private resources.

![Private Route Table](Screenshots/07-Private-Route-Table.png)

### 08. Encrypted EBS Storage
Configured encrypted storage for the EC2 instance.

![EBS Encryption](Screenshots/08-Encrypted-EBS-Configuration.png)

### 09. IMDSv2 Hardening
Required IMDSv2 to improve instance metadata security.

![IMDSv2](Screenshots/09-IMDSv2-Hardening.png)

### 10. Endpoint Security Group
Created a security group for the EC2 Instance Connect endpoint.

![Endpoint Security](Screenshots/10-Endpoint-Security-Group.png)

### 11. Restricted SSH Access
Restricted SSH access to the approved endpoint.

![SSH Access](Screenshots/11-Restricted-SSH.png)

### 12. Private Connection Endpoint
Configured secure connectivity to the private EC2 instance.

![Connection Endpoint](Screenshots/12-Private-Connect-Endpoint.png)

### 13. EC2 Instance
Verified that the private Ubuntu instance was running and healthy.

![EC2](Screenshots/13-EC2-Healthy-Private-Instance.png)

### 14. SSH Hardening
Configured SSH security settings on Ubuntu.

![SSH Hardening](Screenshots/14-SSH-Hardening-Configuration.png)

### 15. SSH Reconnection
Verified that secure SSH access still worked.

![SSH Reconnection](Screenshots/15-Private-SSH-Reconnection.png)

## Logging and Monitoring

### 16. CloudTrail Event History
Monitored AWS API activity using CloudTrail.

![CloudTrail](Screenshots/16-CloudTrail-Event-History.png)

### 17. CloudTrail Event Investigation
Reviewed the details of an AWS API event.

![Event Investigation](Screenshots/17-CloudTrail-Request-Analysis.png)

### 18. Log Integrity Validation
Configured log integrity validation to help detect unauthorized changes.

![Log Integrity](Screenshots/18-CloudTrail-Integrity-Validation.png)

### 19. S3 Versioning
Enabled versioning to protect stored log files.

![Versioning](Screenshots/19-S3-Versioning.png)

### 20. S3 Encryption
Configured encryption for stored S3 objects.

![S3 Encryption](Screenshots/20-S3-Encryption-Settings.png)

### 21. S3 Public Access Protection
Blocked public access to the log storage bucket.

![Public Access Protection](Screenshots/21-S3-Public-Access-Blocked.png)

### 22. CloudTrail Log Delivery
Verified that CloudTrail logs were delivered to S3.

![Log Delivery](Screenshots/22-CloudTrail-Delivered-Logs.png)

## Threat Detection and Incident Response

### 23. GuardDuty Sample Findings
Generated simulated security findings for testing.

![GuardDuty](Screenshots/23-GuardDuty-Sample-Findings.png)

### 24. Threat Analysis
Reviewed related simulated security findings.

![Threat Analysis](Screenshots/24-GuardDuty-Correlated-Threat-Signals.png)

### 25. Malware Investigation
Investigated a simulated malware-related finding.

![Malware Investigation](Screenshots/25-GuardDuty-Simulated-Malware-Investigation.png)

### 26. Quarantine Security Group
Created a dedicated security group for incident containment.

![Quarantine](Screenshots/26-Quarantine-Security-Group.png)

### 27. Lambda Function Test
Successfully tested the Python incident response function.

![Lambda Test](Screenshots/27-Lambda-Successful-Test.png)

### 28. EventBridge Rule
Configured EventBridge to route GuardDuty findings.

![EventBridge](Screenshots/28-EventBridge-Rule.png)

### 29. Lambda Integration
Connected EventBridge to the Lambda function.

![Lambda Target](Screenshots/29-EventBridge-Lambda-Target.png)

### 30. CloudWatch Logs
Reviewed automated threat classification and response logs.

![CloudWatch](Screenshots/30-CloudWatch-Automated-Threat-Triage.png)

### 31. SNS Subscription
Confirmed the email subscription for security alerts.

![SNS](Screenshots/31-SNS-Confirmed-Subscription.png)

### 32. Least-Privilege SNS Policy
Restricted Lambda publishing permissions to the designated SNS topic.

![IAM Policy](Screenshots/32-IAM-Least-Privilege-SNS-Policy.png)

## Security Testing and Automated Quarantine

### 33. Multi-Factor Authentication
Verified that MFA was enabled for the root and IAM users.

![MFA](Screenshots/33-IAM-MFA-Enabled.png)

### 34. Security Alert
Received an email alert for a simulated critical threat.

![Security Alert](Screenshots/34-SNS-Initial-Alert.png)

### 35. Original Instance Security
Verified the instance's normal security group and SSH configuration.

![Instance Security](Screenshots/35-Original-Instance-Security.png)

### 36. Manual Quarantine
Verified that quarantine blocked a new SSH connection.

![Manual Quarantine](Screenshots/36-Manual-Quarantine-SSH-Blocked.png)

### 37. Server Recovery
Restored the original security group and regained SSH access.

![Recovery](Screenshots/37-Manual-Recovery-SSH.png)

### 38. Updated Python Function
Deployed the updated Lambda incident response code.

![Lambda Code](Screenshots/38-Lambda-Updated-Code.png)

### 39. Quarantine IAM Policy
Configured scoped permissions for quarantine operations.

![Quarantine Policy](Screenshots/39-Scoped-ENI-IAM-Policy.png)

### 40. Dry-Run Test
Verified quarantine authorization without modifying the instance.

![Dry Run](Screenshots/40-Quarantine-Dry-Run.png)

### 41. Dry-Run Email Alert
Received an email confirming the successful dry-run test.

![Dry Run Alert](Screenshots/41-Dry-Run-Alert-Email.png)

### 42. Unauthorized Instance Protection
Verified that the function rejected an unauthorized instance.

![Unauthorized Instance](Screenshots/42-Unauthorized-Target-Rejected.png)

### 43. Unauthorized Instance Alert
Received an email confirming that the unauthorized target was blocked.

![Unauthorized Alert](Screenshots/43-Unauthorized-Target-Alert.png)

### 44. Automated Quarantine
Successfully executed an approved live quarantine test.

![Automated Quarantine](Screenshots/44-Live-Quarantine-Execution.png)

### 45. Quarantine Verification
Confirmed that the instance was attached to the quarantine security group with no inbound or outbound rules.

![Quarantine Verification](Screenshots/45-Live-Quarantine-Confirmed.png)

## Final Notes

- All security threats were simulated in a controlled AWS lab.
- Live automated quarantine required explicit approval.
- Recovery was performed manually.
- Sensitive AWS identifiers and personal information were redacted.

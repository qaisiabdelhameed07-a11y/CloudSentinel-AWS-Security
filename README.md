# CloudSentinel — AWS Cloud Security Lab
## Portfolio screenshot index

These 45 curated screenshots document the AWS lab built by Abdel Hameed Al-Qaisi. Screenshots are ordered by milestone and supplied as PNGs. Opaque masks cover selected account, resource, access, request, and personal identifiers; some screenshots are cropped to remove unnecessary or sensitive details. The original screenshots are unchanged.

### 1. Identity, networking and instance hardening

| File number | Evidence |
|---|---|
| 01 | IAM administrator group configuration |
| 02 | Dedicated CloudSentinel VPC |
| 03 | Public and private subnets |
| 04 | Internet gateway |
| 05 | Public route table |
| 06 | Public subnet association |
| 07 | Private route table |
| 08 | Encrypted EBS launch configuration |
| 09 | IMDSv2 instance metadata hardening configuration |
| 10 | EC2 Instance Connect endpoint security group |
| 11 | Restricted SSH security group rule |
| 12 | Private EC2 Instance Connect endpoint |
| 13 | Healthy private EC2 instance |
| 14 | SSH hardening configuration |
| 15 | Successful private SSH reconnection |

### 2. Audit logging and protected storage

| File number | Evidence |
|---|---|
| 16 | CloudTrail event history |
| 17 | CloudTrail API request investigation |
| 18 | CloudTrail log file integrity validation |
| 19 | S3 versioning |
| 20 | S3 encryption settings |
| 21 | S3 public access block |
| 22 | CloudTrail log objects delivered to S3 |

### 3. Detection, investigation and automated response workflow

| File number | Evidence |
|---|---|
| 23 | GuardDuty generated sample findings |
| 24 | Correlated simulated threat signals |
| 25 | Investigation of a simulated malware finding |
| 26 | Quarantine security group configuration |
| 27 | Successful Lambda test |
| 28 | EventBridge detection rule |
| 29 | Lambda target configured in EventBridge |
| 30 | CloudWatch logs from the automated triage workflow |
| 31 | Confirmed SNS notification subscription |
| 32 | IAM policy granting scoped SNS publishing permissions |

### 4. Controlled containment, authorization and recovery tests

| File number | Evidence |
|---|---|
| 33 | Root and IAM user MFA enabled |
| 34 | SNS email alert delivered for initial simulated critical finding |
| 35 | Original private-instance security group and restricted SSH |
| 36 | New SSH connection fails during manual quarantine |
| 37 | Successful private SSH connection after manual recovery |
| 38 | Updated incident response Lambda deployed |
| 39 | Scoped IAM policy for network interface attribute changes |
| 40 | Authorized dry-run passes without changing network configuration |
| 41 | Dry-run result delivered by SNS email |
| 42 | Unauthorized instance rejected by application allowlist |
| 43 | Rejected target result delivered by SNS email |
| 44 | Approved simulated critical event requests live quarantine (dry-run disabled) |
| 45 | EC2 security tab confirms quarantine group with no inbound or outbound rules |

### Evidence and limitations

- GuardDuty findings and critical threat test events were simulated; no real compromise is claimed.
- Screenshots 36–37 show a manual quarantine connectivity test and subsequent successful SSH login. Screenshots 44–45 show the separate, approved live Lambda test and the actual quarantine group attachment.
- A rule-free quarantine group blocks new ordinary connections; existing tracked connections and certain AWS infrastructure traffic may require additional containment measures.
- The Lambda rejects unauthorized instance IDs and checks the lab network configuration. The dry-run test checks AWS API authorization without applying changes.
- Ordinary GuardDuty-triggered findings are recommendation-only in this lab; the live response used an explicitly approved lab event. Recovery was manual.
- The final restoration after the live Lambda test was reported by the lab operator; these images do not include a separate screenshot of that final restoration.
- Some configuration values and identifiers have been hidden. The originals are unchanged.
- Review every image before publication. Never publish AWS credentials, private keys, email subscription links, or unredacted personal information.

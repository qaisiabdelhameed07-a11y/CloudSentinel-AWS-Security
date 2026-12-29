# Incident Response Report

**Project:** CloudSentinel
**Analyst:** Abdel Hameed Al-Qaisi
**Threat:** Simulated critical EC2 finding
**Severity:** 9.5/10

## What Happened

I simulated a critical security threat in my AWS lab
to see how my incident response system would handle it.

## What I Did

- Reviewed sample findings in GuardDuty.
- Used Lambda to classify the threat and send an email alert.
- Tested whether quarantine blocked SSH access.
- Fixed an IAM permission error without granting full EC2 access.
- Tested the Python function in dry-run mode.
- Verified that unauthorized instances were rejected.
- Successfully automated quarantine in an approved lab test.
- Restored the original security group and regained SSH access.

## Results

The quarantine request succeeded, and I confirmed that
the quarantine security group was attached.
Email alerts worked, and the server was recovered.

## What I Learned

I learned how AWS security services work together,
why least privilege matters, and the importance of
testing automation before allowing real changes.

This was a simulated lab incident.
Live quarantine required approval, and recovery was manual.

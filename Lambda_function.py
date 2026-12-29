import os
import boto3
from botocore.exceptions import ClientError

ec2 = boto3.client("ec2")
sns = boto3.client("sns")

LAB_INSTANCE = os.environ["LAB_INSTANCE_ID"]
QUARANTINE_SG = os.environ["QUARANTINE_SG_ID"]
ORIGINAL_SG = os.environ["ORIGINAL_SG_ID"]
TOPIC_ARN = os.environ["TOPIC_ARN"]
DRY_RUN = os.environ.get("DRY_RUN", "true").lower() != "false"


def quarantine_instance(instance_id):
    if instance_id != LAB_INSTANCE:
        return "Blocked: instance is not authorized"

    response = ec2.describe_instances(
        InstanceIds=[instance_id]
    )

    instance = response["Reservations"][0]["Instances"][0]

    if len(instance["NetworkInterfaces"]) != 1:
        return "Blocked: unexpected network configuration"

    current_groups = {
        group["GroupId"]
        for group in instance["SecurityGroups"]
    }

    if current_groups == {QUARANTINE_SG}:
        return "Instance already quarantined"

    if current_groups != {ORIGINAL_SG}:
        return "Blocked: unexpected security groups"

    group = ec2.describe_security_groups(
        GroupIds=[QUARANTINE_SG]
    )["SecurityGroups"][0]

    if (
        group["VpcId"] != instance["VpcId"]
        or group["IpPermissions"]
        or group["IpPermissionsEgress"]
    ):
        return "Blocked: unsafe quarantine configuration"

    try:
        ec2.modify_network_interface_attribute(
            NetworkInterfaceId=instance["NetworkInterfaces"][0]["NetworkInterfaceId"],
            Groups=[QUARANTINE_SG],
            DryRun=DRY_RUN
        )

    except ClientError as error:
        if DRY_RUN and error.response["Error"]["Code"] == "DryRunOperation":
            return "DRY RUN PASSED - no changes made"
        raise

    return "Quarantine request successful"


def lambda_handler(event, context):
    finding = event.get("detail", {})
    severity = float(finding.get("severity", 0))
    threat = finding.get("type", "Unknown")

    instance_id = (
        finding.get("resource", {})
        .get("instanceDetails", {})
        .get("instanceId")
    )

    if severity >= 9:
        action = "Critical - Recommend quarantine"

        if (
            event.get("source") == "cloudsentinel.lab"
            and event.get("approved") is True
        ):
            action = quarantine_instance(instance_id)

    elif severity >= 7:
        action = "High - Investigate"

    elif severity >= 4:
        action = "Medium - Review required"

    else:
        action = "Low - Monitor"

    result = {
        "threat": threat,
        "severity": severity,
        "response": action,
        "dry_run": DRY_RUN
    }

    print(result)

    if severity >= 7:
        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject="CloudSentinel Security Alert",
            Message=str(result)
        )

    return result

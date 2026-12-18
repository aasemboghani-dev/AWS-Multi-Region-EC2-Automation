
import boto3
import os
from datetime import datetime
from zoneinfo import ZoneInfo

DRY_RUN = os.environ.get(
    "DRY_RUN", "true"
).lower() == "true"

INSTANCES = [
    {
        "name": "Singapore",
        "id": "i-07159a2ca75b311e5",
        "region": "ap-southeast-1",
        "timezone": "Asia/Singapore",
        "start": "09:00",
        "stop": "13:00"
    },
    {
        "name": "Virginia",
        "id": "i-0ae5912f06bd8b037",
        "region": "us-east-1",
        "timezone": "America/New_York",
        "start": "02:00",
        "stop": "06:00"
    },
    {
        "name": "Mumbai",
        "id": "i-0d4d4bf04914d68a3",
        "region": "ap-south-1",
        "timezone": "Asia/Kolkata",
        "start": "19:00",
        "stop": "23:00"
    },
    {
        "name": "Frankfurt",
        "id": "i-0a3a5c55e98a41c6d",
        "region": "eu-central-1",
        "timezone": "Europe/Berlin",
        "start": "15:00",
        "stop": "17:00"
    }
]


def lambda_handler(event, context):

    results = []

    for item in INSTANCES:

        try:
            local_now = datetime.now(
                ZoneInfo(item["timezone"])
            )

            current_time = local_now.strftime("%H:%M")

            should_run = (
                item["start"] <= current_time < item["stop"]
            )

            ec2 = boto3.client(
                "ec2",
                region_name=item["region"]
            )

            response = ec2.describe_instances(
                InstanceIds=[item["id"]]
            )

            state = response["Reservations"][0][
                "Instances"
            ][0]["State"]["Name"]

            action = "NO ACTION"

            if should_run and state == "stopped":
                action = "START"

                if not DRY_RUN:
                    ec2.start_instances(
                        InstanceIds=[item["id"]]
                    )

            elif not should_run and state == "running":
                action = "STOP"

                if not DRY_RUN:
                    ec2.stop_instances(
                        InstanceIds=[item["id"]]
                    )

            result = {
                "name": item["name"],
                "region": item["region"],
                "local_time": current_time,
                "state": state,
                "action": action,
                "dry_run": DRY_RUN
            }

            results.append(result)
            print(result)

        except Exception as error:
            result = {
                "name": item["name"],
                "region": item["region"],
                "error": str(error)
            }

            results.append(result)
            print(result)

    return {
        "statusCode": 200,
        "results": results
    }


# AWS Multi-Region EC2 Automation

## Project Overview

A serverless AWS automation project designed to automatically start and stop EC2 instances across four AWS regions based on their respective local time zones.

The project aims to reduce unnecessary cloud computing costs and eliminate manual EC2 instance management.

## AWS Services Used

- Amazon EC2
- AWS Lambda
- Amazon EventBridge Scheduler
- Amazon CloudWatch
- AWS IAM
- Python and Boto3

## Architecture

```mermaid
flowchart TD
    A[EventBridge Scheduler - Every 5 Minutes] --> B[AWS Lambda - Python]
    B --> C[Singapore EC2]
    B --> D[Virginia EC2]
    B --> E[Mumbai EC2]
    B --> F[Frankfurt EC2]
    B --> G[CloudWatch Logs]
    H[IAM Permissions] --> B
```

## Multi-Region Scheduling

| Region | AWS Region Code | Start Time | Stop Time |
|---|---|---|---|
| Singapore | ap-southeast-1 | 09:00 AM | 01:00 PM |
| Virginia | us-east-1 | 02:00 AM | 06:00 AM |
| Mumbai | ap-south-1 | 07:00 PM | 11:00 PM |
| Frankfurt | eu-central-1 | 03:00 PM | 05:00 PM |

All schedules use their respective local time zones.

## Key Features

- Automated EC2 start and stop operations
- Multi-region resource management
- Time zone-aware scheduling
- Serverless architecture
- Execution every five minutes
- Dry-run testing mode
- CloudWatch execution logging
- Instance state validation
- Exception handling
- Cloud cost optimization

## Implementation

1. Created EC2 instances across four AWS regions.
2. Configured IAM permissions for Lambda.
3. Developed Python automation using Boto3.
4. Configured region-specific time zones.
5. Tested automation using dry-run mode.
6. Enabled actual EC2 start and stop operations.
7. Configured EventBridge Scheduler.
8. Monitored executions using CloudWatch.

## Configuration

Replace placeholder instance IDs in lambda_function.py
with your own EC2 instance IDs.

Configure the Lambda environment variable:

- DRY_RUN=true for simulation
- DRY_RUN=false for actual operations

EventBridge schedule expression:

`rate(5 minutes)`

## Project Screenshots

### AWS Console Screenshot 1

![AWS Screenshot 1](Screenshot%202026-12-18%20150545.png)

### AWS Console Screenshot 2

![AWS Screenshot 2](Screenshot%202026-12-18%20150614.png)

### AWS Console Screenshot 3

![AWS Screenshot 3](Screenshot%202026-12-18%20150653.png)

### AWS Console Screenshot 4

![AWS Screenshot 4](Screenshot%202026-12-18%20150745.png)

## Testing and Validation

- Dry-run testing completed.
- EC2 stop operations tested successfully.
- Lambda execution verified.
- CloudWatch logging verified.
- EventBridge Scheduler enabled.
- Automatic START execution log verification pending.

## Future Improvements

- SNS email notifications
- CloudWatch error alarms
- Tag-based EC2 discovery
- Infrastructure as Code using Terraform
- Centralized configuration management

## Author

Asim Boghani

GitHub: https://github.com/aasemboghani-dev

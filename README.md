# AWS Multi-Region EC2 Automation

## Project Overview

A serverless AWS automation project that manages EC2 instances across four global AWS regions using region-specific operating schedules.

The project is designed to reduce unnecessary EC2 runtime, optimize cloud costs, and eliminate manual instance management.

## AWS Services Used

- Amazon EC2
- AWS Lambda
- Amazon EventBridge Scheduler
- Amazon CloudWatch
- AWS IAM
- Python and Boto3

## Project Architecture

```mermaid
graph TD
    A[EventBridge Scheduler - Every 5 Minutes] --> B[AWS Lambda - Frankfurt]
    B --> C[EC2 Singapore]
    B --> D[EC2 Virginia]
    B --> E[EC2 Mumbai]
    B --> F[EC2 Frankfurt]
    B --> G[CloudWatch Logs]
    H[IAM Role] --> B
```

## Multi-Region Scheduling

| Location | AWS Region | Start Time | Stop Time |
|---|---|---|---|
| Singapore | ap-southeast-1 | 09:00 | 13:00 |
| Virginia | us-east-1 | 02:00 | 06:00 |
| Mumbai | ap-south-1 | 19:00 | 23:00 |
| Frankfurt | eu-central-1 | 15:00 | 17:00 |

All schedules use the respective region's local time zone.

## Key Features

- Automated EC2 START and STOP operations
- Centralized Lambda function
- Multi-region resource management
- Time zone-aware scheduling
- Execution every five minutes
- Dry-run testing mode
- CloudWatch execution logging
- Exception handling
- Instance state validation

## Implementation

1. Launch EC2 instances across four AWS regions.
2. Configure IAM permissions for EC2 operations.
3. Create a Python-based AWS Lambda function.
4. Configure region-specific operating hours.
5. Validate automation using dry-run mode.
6. Enable real EC2 operations.
7. Configure EventBridge Scheduler.
8. Monitor execution through CloudWatch Logs.

## Testing Results

- Dry-run testing: Successful
- EC2 STOP testing: Successful
- Expected running and stopped states: Verified
- Multi-region Lambda execution: Successful
- CloudWatch logging: Verified
- Automatic START event log: Final verification pending

## Cost Optimization

The automation reduces unnecessary EC2 compute runtime by stopping instances outside configured operating hours. Storage and other AWS charges may still apply.

## Future Improvements

- CloudWatch alarms and SNS notifications
- Tag-based EC2 discovery
- Terraform infrastructure deployment
- Automated cost reporting
- Improved error reporting

## Author

Asim Boghani

GitHub: https://github.com/aasemboghani-dev

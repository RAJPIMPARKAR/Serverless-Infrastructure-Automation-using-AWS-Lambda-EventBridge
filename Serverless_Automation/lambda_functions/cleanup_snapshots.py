import boto3
import datetime

ec2 = boto3.client('ec2')

def lambda_handler(event, context):
    snapshots = ec2.describe_snapshots(OwnerIds=['self'])['Snapshots']
    cutoff = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=30)

    for s in snapshots:
        start_time = s['StartTime']
        if start_time < cutoff:
            ec2.delete_snapshot(SnapshotId=s['SnapshotId'])
            print(f"Deleted old snapshot: {s['SnapshotId']}")

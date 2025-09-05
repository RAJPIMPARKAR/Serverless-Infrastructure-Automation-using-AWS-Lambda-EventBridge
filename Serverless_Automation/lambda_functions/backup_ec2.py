import boto3
import datetime

ec2 = boto3.client('ec2')

def lambda_handler(event, context):
    # Filter volumes that have tag Backup=Yes
    volumes = ec2.describe_volumes(
        Filters=[{'Name': 'tag:Backup', 'Values': ['Yes']}]
    )['Volumes']

    for v in volumes:
        volume_id = v['VolumeId']
        date = datetime.datetime.now().strftime("%Y-%m-%d")
        snap = ec2.create_snapshot(
            VolumeId=volume_id,
            Description=f"Backup of {volume_id} on {date}",
            TagSpecifications=[
                {
                    'ResourceType': 'snapshot',
                    'Tags': [
                        {'Key': 'Backup', 'Value': 'Yes'},
                        {'Key': 'CreatedBy', 'Value': 'Lambda'},
                        {'Key': 'Date', 'Value': date}
                    ]
                }
            ]
        )
        print(f"Snapshot created: {snap['SnapshotId']}")

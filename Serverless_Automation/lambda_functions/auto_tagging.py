import boto3

ec2 = boto3.client('ec2')

def lambda_handler(event, context):
    instances = ec2.describe_instances()['Reservations']
    for r in instances:
        for i in r['Instances']:
            instance_id = i['InstanceId']
            ## Example: Auto-tag with Environment=Dev if Name tag exists
            name = [t['Value'] for t in i.get('Tags', []) if t['Key'] == 'Name']
            if name:
                ec2.create_tags(
                    Resources=[instance_id],
                    Tags=[{'Key': 'Environment', 'Value': 'Dev'}]
                )
                print(f"Tagged {instance_id} with Environment=Dev")
                for vol in i.get('BlockDeviceMappings', []):
                    vol_id = vol['Ebs']['VolumeId']
                    ec2.create_tags(
                        Resources=[vol_id],
                        Tags=[{'Key': 'Environment', 'Value': 'Dev'}]
                    )
                    print(f"Tagged volume {vol_id} with Environment=Dev")
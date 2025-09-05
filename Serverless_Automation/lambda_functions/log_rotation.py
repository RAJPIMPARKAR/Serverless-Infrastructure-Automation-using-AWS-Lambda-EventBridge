import boto3

s3 = boto3.client('s3')

def lambda_handler(event, context):
    bucket = "serverless-automation-bucket"  #changes
    s3.put_bucket_lifecycle_configuration(
        Bucket=bucket,
        LifecycleConfiguration={
            'Rules': [
                {
                    'ID': 'LogRotation',
                    'Prefix': '',
                    'Status': 'Enabled',
                    'Expiration': {'Days': 30}
                }
            ]
        }
    )
    print(f"Lifecycle rule applied to {bucket}")

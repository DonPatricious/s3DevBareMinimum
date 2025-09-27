import boto3

divider = '-' * 100

print(divider)
print("AWS S3 Simple bucket explorer")

#creating  s3 client
s3 = boto3.client('s3')

#listing all buckets

response = s3.list_buckets()

print("Buckets")
for bucket in response['Buckets']:
    print(f" -{bucket['Name']}")


print(divider)
print("Exploring objects in each bucket")
for bucket in response['Buckets']:
    print(f"Contents of bucket {bucket['Name']}")
    bucket_objects = s3.list_objects_v2(Bucket=bucket['Name'])
    for obj in bucket_objects.get('Contents', []):
        print(f" - {obj['Key']}, {obj['Size']} bytes")

print(divider)


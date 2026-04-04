import os

import boto3

S3_BUCKET = os.getenv("S3_BUCKET", "rag-s3-bucket-prod")
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")

s3_client = boto3.client("s3", region_name=AWS_REGION)


def upload_to_s3(content: bytes, filename: str, doc_id: str) -> str:
    """Upload raw document bytes to S3 and return the S3 key."""
    key = f"documents/{doc_id}/{filename}"
    s3_client.put_object(Bucket=S3_BUCKET, Key=key, Body=content)
    return key


def download_from_s3(key: str) -> bytes:
    """Download a document from S3 by key."""
    response = s3_client.get_object(Bucket=S3_BUCKET, Key=key)
    return response["Body"].read()

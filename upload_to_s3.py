from dotenv import load_dotenv
import boto3
import os

load_dotenv()


def upload_file(
    local_file_path,
    bucket_name,
    s3_key
):

    aws_access_key = os.getenv(
        "AWS_ACCESS_KEY_ID"
    )

    aws_secret_key = os.getenv(
        "AWS_SECRET_ACCESS_KEY"
    )

    aws_region = os.getenv(
        "AWS_REGION"
    )

    if not aws_access_key:
        raise ValueError(
            "AWS_ACCESS_KEY_ID missing"
        )

    if not aws_secret_key:
        raise ValueError(
            "AWS_SECRET_ACCESS_KEY missing"
        )

    if not aws_region:
        raise ValueError(
            "AWS_REGION missing"
        )

    if not os.path.exists(
        local_file_path
    ):
        raise FileNotFoundError(
            f"{local_file_path} does not exist"
        )

    s3 = boto3.client(
        "s3",
        aws_access_key_id=aws_access_key,
        aws_secret_access_key=aws_secret_key,
        region_name=aws_region
    )

    s3.upload_file(
        local_file_path,
        bucket_name,
        s3_key
    )

    print(
        f"Uploaded to s3://{bucket_name}/{s3_key}"
    )
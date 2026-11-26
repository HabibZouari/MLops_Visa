import os

import boto3

from us_visa.constants import AWS_SECRET_ACCESS_KEY_ENV_KEY, AWS_ACCESS_KEY_ID_ENV_KEY, REGION_NAME


class S3Client:

    s3_client = None
    s3_resource = None

    def __init__(self, region_name=REGION_NAME):
        """
        Creates (once) a connection to S3.

        Credentials are never hardcoded: boto3 resolves them through its standard chain
        (AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY env vars - loaded from .env locally -,
        ~/.aws/credentials, or an attached IAM role on EC2).
        """

        if S3Client.s3_resource is None or S3Client.s3_client is None:
            session = boto3.Session(region_name=region_name)
            if session.get_credentials() is None:
                raise Exception(
                    f"No AWS credentials found. Set {AWS_ACCESS_KEY_ID_ENV_KEY} and "
                    f"{AWS_SECRET_ACCESS_KEY_ENV_KEY} in your .env file or environment."
                )

            S3Client.s3_resource = session.resource("s3")
            S3Client.s3_client = session.client("s3")
        self.s3_resource = S3Client.s3_resource
        self.s3_client = S3Client.s3_client

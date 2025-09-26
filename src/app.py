import base64
import os

import boto3


def get_secret_from_aws(secret_name: str) -> str:
    client = boto3.client("secretsmanager", region_name=os.environ["AWS_DEFAULT_REGION"])
    try:
        response = client.get_secret_value(SecretId=secret_name)
        if secret_value := response.get("SecretString"):
            return secret_value
        else:
            secret_value = response.get("SecretBinary")
            secret_value_str = base64.b64decode(secret_value).decode("utf-8")
            return secret_value_str
    except Exception as err:
        raise Exception(f"Cannot read secret {secret_name}: {err}")

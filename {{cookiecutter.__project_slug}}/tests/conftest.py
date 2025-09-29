import base64
import os

import boto3
import pytest
from moto import mock_aws


@pytest.fixture(scope="function", autouse=True)
def environment(monkeypatch):
    # Mocked environment variables
    monkeypatch.setenv("LOG_LEVEL", "INFO")
    # Mocked AWS Credentials for moto
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "testing")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "testing")
    monkeypatch.setenv("AWS_SECURITY_TOKEN", "testing")
    monkeypatch.setenv("AWS_SESSION_TOKEN", "testing")


@pytest.fixture(scope="function")
def secret_client(environment):
    with mock_aws():
        yield boto3.client("secretsmanager", region_name=os.environ["AWS_DEFAULT_REGION"])


@pytest.fixture(scope="function")
def generate_secret(secret_client):
    """
    This fixture is a factory using the above fixture secret_client.
    It returns 2 ways of creating a secret in aws, to be used in pytest parameters.
    This allows to make sure our code can deal with 2 types of secrets (string and binary).
    """

    def _generate_secret(name: str, value: str, use_string: bool = True):
        if use_string:
            secret_client.create_secret(Name=name, SecretString=value)
        else:
            bin_value = base64.b64encode(value.encode("utf-8"))
            secret_client.create_secret(Name=name, SecretBinary=bin_value)

    return _generate_secret

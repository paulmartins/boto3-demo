import pytest

from app import get_secret_from_aws


def test_get_secret_1(environment, secret_client):
    """
    This first simple test is using the out of the box moto fixture `secret_client`
    """
    # Initialise the test: Create a fake secret using the mock secret_client
    secret_name, expected_secret_value = "my-secret-name", "my-secret-value"
    secret_client.create_secret(Name=secret_name, SecretString=expected_secret_value)

    # Testing the function
    actual_secret_value = get_secret_from_aws(secret_name=secret_name)

    # Compare the results
    assert expected_secret_value == actual_secret_value


def test_get_secret_2(environment, generate_secret):
    """
    This second test is a bit more advanced. It is using the fixture factory `generate_secret`.
    It makes it easier to handle the creation of the dummy secret in the mocked secret manager
    """
    # Initialise the test: Create a fake secret using the mock secret_client
    secret_name, expected_secret_value = "my-secret-name", "my-secret-value"
    generate_secret(secret_name, expected_secret_value)

    # Testing the function
    actual_secret_value = get_secret_from_aws(secret_name=secret_name)

    # Compare the results
    assert expected_secret_value == actual_secret_value


@pytest.mark.parametrize("use_secret_string", [True, False])
def test_get_secret_3(environment, generate_secret, use_secret_string):
    """
    This third test is the most complete. It is using the fixture factory `generate_secret`
    with parameters to cater for both string and binary secrets.
    """
    # Initialise the test: Create a fake secret using the mock secret_client
    secret_name, expected_secret_value = "my-secret-name", "my-secret-value"
    generate_secret(secret_name, expected_secret_value, use_secret_string)

    # Testing the function
    actual_secret_value = get_secret_from_aws(secret_name=secret_name)

    # Compare the results
    assert expected_secret_value == actual_secret_value


def test_get_secret_fail(environment):
    """
    This is to make sure our function fails with the proper exception raised
    """
    # Define a secret that we do not create using our fixture
    dummy_secret_name = "secret-not-created"

    # Testing that an exception will be raised
    with pytest.raises(Exception) as err_info:
        get_secret_from_aws(secret_name=dummy_secret_name)

    # Validate the exception message is as expected
    assert str(err_info.value).startswith(f"Cannot read secret {dummy_secret_name}")

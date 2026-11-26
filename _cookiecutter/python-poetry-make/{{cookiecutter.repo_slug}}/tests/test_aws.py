"""
Tests for the `aws_mock` fixture in conftest.py.
"""

import boto3
import pytest

@pytest.mark.usefixtures('aws_mock')
def test_aws_mock_s3() -> None:
    s3 = boto3.client('s3')
    s3.create_bucket(Bucket='example')

    buckets = s3.list_buckets()['Buckets']
    assert [bucket['Name'] for bucket in buckets] == ['example']

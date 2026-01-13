from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
from resources import ResourceManager

from botocore.exceptions import ClientError


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_upload_file1(db: Session, resources: ResourceManager, image: UploadFile):

    # S3 Upload Operation - User Provisioned (Direct SDK)
    try:
        # Get credentials from ResourceManager
        resource_info = resources.get_resource_by_alias(
            "resource_storage_2fe4eab7206340b18e86bea26de35ec1"
        )
        credentials = resource_info["credentials"]

        # Initialize S3 client with user-provided credentials
        s3_client = boto3.client(
            "s3",
            aws_access_key_id=credentials.get("aws_access_key_id"),
            aws_secret_access_key=credentials.get("aws_secret_access_key"),
            region_name=credentials.get("region", "us-east-1"),
        )

        # Upload file to S3 bucket - stream without loading into memory
        await image.seek(0)  # Reset file pointer
        object_key = f"url1/{image.filename}"

        # Get bucket name from credentials
        bucket_name = credentials.get("bucket_name", "None")

        # Use underlying file object for streaming (boto3 handles chunked reads)
        content_type = image.content_type or "application/octet-stream"
        expires_in = 3600

        put_response = s3_client.put_object(
            Bucket=bucket_name,
            Key=object_key,
            Body=image.file,
            ContentType=content_type,
            StorageClass="STANDARD",
            Metadata={},
        )
        presigned_url = s3_client.generate_presigned_url(
            "get_object",
            Params={"Bucket": bucket_name, "Key": object_key},
            ExpiresIn=expires_in,
        )

        upload = {
            "file_key": object_key,
            "file_url": presigned_url,
            "size": getattr(image.file, "size", None)
            or getattr(image.file, "spool_max_size", 0),
            "etag": put_response.get("ETag", "").strip('"'),
            "content_type": content_type,
            "expires_in": expires_in,
        }
    except ClientError as e:
        upload = {"success": False, "error": str(e)}

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"upload": upload},
    }
    return res


async def post_upload_file(db: Session, resources: ResourceManager, image: UploadFile):

    # S3 Upload Operation - User Provisioned (Direct SDK)
    try:
        # Get credentials from ResourceManager
        resource_info = resources.get_resource_by_alias(
            "resource_storage_2fe4eab7206340b18e86bea26de35ec1"
        )
        credentials = resource_info["credentials"]

        # Initialize S3 client with user-provided credentials
        s3_client = boto3.client(
            "s3",
            aws_access_key_id=credentials.get("aws_access_key_id"),
            aws_secret_access_key=credentials.get("aws_secret_access_key"),
            region_name=credentials.get("region", "us-east-1"),
        )

        # Upload file to S3 bucket - stream without loading into memory
        await image.seek(0)  # Reset file pointer
        object_key = f"url/{image.filename}"

        # Get bucket name from credentials
        bucket_name = credentials.get("bucket_name", "None")

        # Use underlying file object for streaming (boto3 handles chunked reads)
        content_type = image.content_type or "application/octet-stream"
        expires_in = 3600

        put_response = s3_client.put_object(
            Bucket=bucket_name,
            Key=object_key,
            Body=image.file,
            ContentType=content_type,
            StorageClass="STANDARD",
            Metadata={},
        )
        presigned_url = s3_client.generate_presigned_url(
            "get_object",
            Params={"Bucket": bucket_name, "Key": object_key},
            ExpiresIn=expires_in,
        )

        upload = {
            "file_key": object_key,
            "file_url": presigned_url,
            "size": getattr(image.file, "size", None)
            or getattr(image.file, "spool_max_size", 0),
            "etag": put_response.get("ETag", "").strip('"'),
            "content_type": content_type,
            "expires_in": expires_in,
        }
    except ClientError as e:
        upload = {"success": False, "error": str(e)}

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"upload": upload},
    }
    return res

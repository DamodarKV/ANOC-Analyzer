import boto3
import json
from config import AWS_ACCESS_KEY, AWS_SECRET_KEY, AWS_REGION, BUCKET_NAME, UPLOAD_FOLDER, EXTRACTED_FOLDER


class S3Service:

    def __init__(self):

        self.s3_client = boto3.client(
            "s3",
            aws_access_key_id=AWS_ACCESS_KEY,
            aws_secret_access_key=AWS_SECRET_KEY,
            region_name=AWS_REGION
        )

    def upload_file(self, file):

        key = f"{UPLOAD_FOLDER}{file.name}"

        self.s3_client.upload_fileobj(
            file,
            BUCKET_NAME,
            key
        )

    def list_files(self):

        response = self.s3_client.list_objects_v2(
            Bucket=BUCKET_NAME,
            Prefix=UPLOAD_FOLDER
        )

        files = []

        if "Contents" in response:

            for obj in response["Contents"]:

                key = obj["Key"]

                if key == UPLOAD_FOLDER or key.endswith("/"):
                    continue

                files.append(key.replace(UPLOAD_FOLDER, ""))

        return files


    def upload_json(self, json_data, file_name):

        json_key = f"{EXTRACTED_FOLDER}{file_name.replace('.docx','.json')}"

        self.s3_client.put_object(
            Bucket=BUCKET_NAME,
            Key=json_key,
            Body=json.dumps(json_data),
            ContentType="application/json"
        )


    def fetch_json(self, file_name):

        json_key = f"{EXTRACTED_FOLDER}{file_name.replace('.docx','.json')}"

        response = self.s3_client.get_object(
            Bucket=BUCKET_NAME,
            Key=json_key
        )

        return json.loads(response["Body"].read())


    def download_json(self, file_name):

        json_key = f"{EXTRACTED_FOLDER}{file_name.replace('.docx','.json')}"

        response = self.s3_client.get_object(
            Bucket=BUCKET_NAME,
            Key=json_key
        )

        return response["Body"].read()

    def fetch_file(self, file_name):

        s3_key = f"{UPLOAD_FOLDER}{file_name}"

        response = self.s3_client.get_object(
            Bucket=BUCKET_NAME,
            Key=s3_key
        )

        return response["Body"].read()
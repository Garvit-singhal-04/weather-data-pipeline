from dotenv import load_dotenv
import os
from datetime import datetime

from extract import extract_data
from upload_to_s3 import upload_file

load_dotenv()

BUCKET_NAME = os.getenv(
    "BUCKET_NAME"
)

if not BUCKET_NAME:
    raise ValueError(
        "BUCKET_NAME missing in .env"
    )

today = datetime.now()

s3_key = (
    f"raw/"
    f"year={today.year}/"
    f"month={today.month:02d}/"
    f"day={today.day:02d}/"
    f"data_1.json"
)

print("Starting pipeline")

extract_data()

upload_file(
    local_file_path="raw_data.json",
    bucket_name=BUCKET_NAME,
    s3_key=s3_key
)

print("Pipeline completed successfully")
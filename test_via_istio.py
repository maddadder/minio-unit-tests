from minio import Minio
from dotenv import load_dotenv
import os

load_dotenv()

LOCAL_FILE_PATH = "saved_models/R_hat3.zip"
ACCESS_KEY = os.environ.get('ACCESS_KEY')
[REDACTED-kv_secret]('[REDACTED-kv_secret]')

MINIO_CLIENT = Minio("minio.18e7-091a-7bb4-d81e.neoncluster.io", access_key=ACCESS_KEY, [REDACTED-kv_secret], secure=True)
MINIO_BUCKET_NAME = "test-bucket"
if __name__ == "__main__":
    found = MINIO_CLIENT.bucket_exists(MINIO_BUCKET_NAME)
    if not found:
       MINIO_CLIENT.make_bucket(MINIO_BUCKET_NAME)
    else:
       print("Bucket already exists") 

    MINIO_CLIENT.fput_object(MINIO_BUCKET_NAME, "R_hat3.zip", LOCAL_FILE_PATH)    
    print("It is successfully uploaded to bucket")

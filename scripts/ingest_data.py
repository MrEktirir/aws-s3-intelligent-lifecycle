import subprocess
from pathlib import Path
from urllib.parse import urlencode

import boto3

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
INFRA_DIR = ROOT_DIR / "infrastructure"

PROFILE = "s3-lifecycle"
REGION = "eu-central-1"

CLASSIFICATION = {
    "sales": {
        "category": "sales",
        "retention": "365-days",
        "strategy": "transition"
    },
    "logs": {
        "category": "logs",
        "retention": "30-days",
        "strategy": "expiration"
    },
    "reports": {
        "category": "reports",
        "retention": "7-years",
        "strategy": "archive"
    },
    "events": {
        "category": "events",
        "retention": "365-days",
        "strategy": "intelligent-tiering"
    }
}

def get_bucket_name():
    return subprocess.check_output(
        ["terraform", "output", "-raw", "bucket_name"],
        cwd=INFRA_DIR,
        text=True
    ).strip()

def create_s3_client():
    session = boto3.Session(
        profile_name=PROFILE
    )

    return session.client(
        "s3",
        region_name=REGION
    )

def upload_object(s3, bucket_name, file_path):
    key = file_path.relative_to(DATA_DIR).as_posix()

    category = file_path.relative_to(DATA_DIR).parts[0]

    tags = CLASSIFICATION[category]

    s3.upload_file(
        Filename=str(file_path),
        Bucket=bucket_name,
        Key=key,
        ExtraArgs={
            "StorageClass": "STANDARD",
            "ContentType": "application/octet-stream",
            "Tagging": urlencode(tags)
        }
    )

    print(f"Uploaded: {key}")

def main():
    bucket_name = get_bucket_name()
    s3 = create_s3_client()

    files = sorted(DATA_DIR.rglob("*.bin"))

    total_files = 0
    total_bytes = 0

    print(f"Target bucket: {bucket_name}")
    print(f"Discovered files: {len(files)}\n")

    for file_path in files:
        upload_object(s3, bucket_name, file_path)

        total_files += 1
        total_bytes += file_path.stat().st_size

    print("\nIngestion Summary")
    print("-" * 40)
    print(f"Uploaded files: {total_files}")
    print(f"Uploaded size: {total_bytes / (1024 ** 2):.2f} MiB")

if __name__ == "__main__":
    main()
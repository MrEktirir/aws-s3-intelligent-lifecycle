resource "random_id" "bucket_suffix" {
  byte_length = 4
}

resource "aws_s3_bucket" "lifecycle" {
  bucket = "intelligent-lifecycle-${random_id.bucket_suffix.hex}"

  tags = {
    Name        = "Intelligent Lifecycle Platform"
    Project     = "S3 Lifecycle Optimization"
    Environment = "Development"
  }
}
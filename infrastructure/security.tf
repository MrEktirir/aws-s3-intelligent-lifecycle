resource "aws_s3_bucket_public_access_block" "lifecycle" {
  bucket = aws_s3_bucket.lifecycle.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_ownership_controls" "lifecycle" {
  bucket = aws_s3_bucket.lifecycle.id

  rule {
    object_ownership = "BucketOwnerEnforced"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "lifecycle" {
  bucket = aws_s3_bucket.lifecycle.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}
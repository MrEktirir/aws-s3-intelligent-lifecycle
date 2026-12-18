resource "aws_s3_bucket_lifecycle_configuration" "lifecycle" {
  bucket = aws_s3_bucket.lifecycle.id

  rule {
    id     = "sales-lifecycle"
    status = "Enabled"

    filter {
      and {
        prefix = "sales/"
        tags = {
          strategy = "transition"
        }
      }
    }

    transition {
      days          = 30
      storage_class = "STANDARD_IA"
    }

    transition {
      days          = 90
      storage_class = "GLACIER_IR"
    }

    expiration {
      days = 365
    }
  }

  rule {
    id     = "logs-expiration"
    status = "Enabled"

    filter {
      and {
        prefix = "logs/"
        tags = {
          strategy = "expiration"
        }
      }
    }

    expiration {
      days = 30
    }
  }

  rule {
    id     = "reports-archive"
    status = "Enabled"

    filter {
      and {
        prefix = "reports/"
        tags = {
          strategy = "archive"
        }
      }
    }

    transition {
      days          = 30
      storage_class = "GLACIER"
    }

    transition {
      days          = 180
      storage_class = "DEEP_ARCHIVE"
    }

    expiration {
      days = 2555
    }
  }

  rule {
    id     = "events-expiration"
    status = "Enabled"

    filter {
      and {
        prefix = "events/"
        tags = {
          strategy = "intelligent-tiering"
        }
      }
    }

    expiration {
      days = 365
    }
  }
}


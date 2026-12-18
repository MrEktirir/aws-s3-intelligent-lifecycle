resource "aws_s3_bucket_intelligent_tiering_configuration" "events" {
  bucket = aws_s3_bucket.lifecycle.id
  name   = "events-archive-tiers"
  status = "Enabled"

  filter {
    prefix = "events/"

    tags = {
      strategy = "intelligent-tiering"
    }
  }

  tiering {
    access_tier = "ARCHIVE_ACCESS"
    days        = 120
  }

  tiering {
    access_tier = "DEEP_ARCHIVE_ACCESS"
    days        = 180
  }
}
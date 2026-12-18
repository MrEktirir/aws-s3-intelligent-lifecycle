resource "aws_s3_bucket_inventory" "lifecycle" {
  bucket = aws_s3_bucket.lifecycle.id
  name   = "daily-storage-inventory"

  enabled                  = true
  included_object_versions = "Current"

  schedule {
    frequency = "Daily"
  }

  destination {
    bucket {
      bucket_arn = aws_s3_bucket.inventory.arn
      account_id = data.aws_caller_identity.current.account_id
      format     = "Parquet"
      prefix     = "inventory"

      encryption {
        sse_s3 {}
      }
    }
  }

  optional_fields = [
    "Size",
    "LastModifiedDate",
    "StorageClass",
    "EncryptionStatus",
    "IntelligentTieringAccessTier"
  ]

  depends_on = [
    aws_s3_bucket_policy.inventory
  ]
}
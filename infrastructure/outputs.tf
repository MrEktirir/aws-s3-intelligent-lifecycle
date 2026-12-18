output "bucket_name" {
  value = aws_s3_bucket.lifecycle.bucket
}

output "bucket_arn" {
  value = aws_s3_bucket.lifecycle.arn
}
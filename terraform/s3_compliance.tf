resource "aws_kms_key" "log_encryption" {
  description             = "KMS Key for SecOps CloudTrail Ingestion Storage"
  deletion_window_in_days = 30
  enable_key_rotation     = true
}

resource "aws_s3_bucket" "secops_log_bucket" {
  bucket        = "kelvin-secops-compliance-logs-production"
  force_destroy = false
}

resource "aws_s3_bucket_object_lock_configuration" "dora_compliance_lock" {
  bucket = aws_s3_bucket.secops_log_bucket.id

  rule {
    default_retention {
      mode = "COMPLIANCE"
      days = 365
    }
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "s3_kms_encryption" {
  bucket = aws_s3_bucket.secops_log_bucket.id

  rule {
    apply_server_side_encryption_by_default {
      kms_master_key_id = aws_kms_key.log_encryption.arn
      sse_algorithm     = "aws:kms"
    }
  }
}

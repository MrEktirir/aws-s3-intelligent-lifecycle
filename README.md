cat > README.md <<'EOF'
# AWS S3 Intelligent Lifecycle & Cost Optimization

## Project Overview

An AWS data storage platform designed to optimize storage costs
through automated lifecycle management, storage class transitions,
intelligent tiering, archival strategies, and inventory reporting.

The infrastructure is provisioned using Terraform, while Python
and Boto3 are used for synthetic data generation and ingestion.

## Architecture

```mermaid
flowchart TD
    A[Python Data Generator] --> B[Boto3 Ingestion]
    B --> C[S3 Data Bucket]

    C --> D[Sales]
    C --> E[Logs]
    C --> F[Reports]
    C --> G[Events]

    D --> H[Standard-IA]
    H --> I[Glacier Instant Retrieval]

    E --> J[Expiration]

    F --> K[Glacier Flexible Retrieval]
    K --> L[Deep Archive]

    G --> M[Intelligent-Tiering]

    C --> N[S3 Inventory]
    N --> O[Inventory Bucket - Parquet]

    C -. Account-level monitoring .-> P[S3 Storage Lens]
```

## Technologies

- Amazon S3
- S3 Lifecycle Policies
- S3 Intelligent-Tiering
- S3 Glacier
- S3 Inventory
- S3 Storage Lens
- Terraform
- Python
- Boto3
- AWS CLI
- AWS IAM Identity Center
- GitHub Codespaces

## Project Structure

```text
aws-s3-intelligent-lifecycle/
├── infrastructure/
│   ├── providers.tf
│   ├── storage.tf
│   ├── security.tf
│   ├── lifecycl.tf
│   ├── intelligent_tiering.tf
│   ├── inventory_storage.tf
│   ├── inventory_policy.tf
│   ├── inventory.tf
│   ├── outputs.tf
│   └── .terraform.lock.hcl
├── scripts/
│   ├── generate_data.py
│   └── ingest_data.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Data Storage Strategy

| Dataset | Strategy | Retention |
|---|---|---|
| Sales | Storage class transitions | 365 days |
| Logs | Automatic expiration | 30 days |
| Reports | Long-term archival | 2555 days |
| Events | Intelligent-Tiering | 365 days |

Object tags and prefixes are used to classify datasets and
associate them with the appropriate lifecycle rules.

## Lifecycle Policies

### Sales

- Transition to Standard-IA after 30 days
- Transition to Glacier Instant Retrieval after 90 days
- Expire after 365 days

### Logs

- Expire after 30 days

### Reports

- Transition to Glacier Flexible Retrieval after 30 days
- Transition to Glacier Deep Archive after 180 days
- Expire after 2555 days

### Events

- Store objects using S3 Intelligent-Tiering
- Enable Archive Access after 120 days of inactivity
- Enable Deep Archive Access after 180 days of inactivity
- Expire after 365 days

## Storage Classes

Seven storage classes were demonstrated during the project.

| Storage Class | Objects | Size (MiB) |
|---|---:|---:|
| Standard | 75 | 38.00 |
| Standard-IA | 1 | 0.50 |
| One Zone-IA | 1 | 0.50 |
| Intelligent-Tiering | 20 | 10.00 |
| Glacier Instant Retrieval | 1 | 2.00 |
| Glacier Flexible Retrieval | 1 | 2.00 |
| Glacier Deep Archive | 1 | 2.00 |
| Total | 100 | 55.00 |

Storage classes were demonstrated using manual object transitions.
Automated lifecycle rules were provisioned and verified separately.

Long-term automatic transitions were not observed because their
configured transition periods exceed the duration of the lab.

## Glacier Restore

The archival retrieval workflow was demonstrated by:

- Attempting to retrieve an archived object
- Receiving the InvalidObjectState response
- Attempting to submit a Bulk restore request
- Inspecting the restore status using HeadObject

An ongoing restore operation was confirmed.
The completed restoration and its retrieval tier were not verified.

## S3 Inventory

A separate S3 bucket was provisioned to receive daily inventory
reports in Parquet format.

The inventory configuration includes:

- Object size
- Storage class
- Last modified date
- Encryption status
- Intelligent-Tiering access tier

The inventory configuration was successfully verified through
the AWS CLI. Delivery of the first daily report was not verified.

## S3 Storage Lens

The existing account-level Storage Lens dashboard was inspected
using the AWS CLI.

- Dashboard: default-account-dashboard
- Home region: us-east-1
- Status: Enabled
- Advanced metrics: Not configured

The existing dashboard was not modified.

## Security

- S3 Block Public Access
- Server-side encryption using SSE-S3
- Bucket owner enforced object ownership
- IAM Identity Center authentication
- No AWS credentials stored in source control

## Cost Optimization Analysis

The monthly storage cost of the observed data distribution was
compared against an equivalent Standard-only storage configuration.

| Metric | Result |
|---|---:|
| Total objects | 100 |
| Total data | 55 MiB |
| Standard-only monthly storage | $0.001316 |
| Mixed storage monthly cost | $0.001181 |
| Estimated base storage savings | 10.22% |

### Projected 10 TiB Scenario

Assuming the same distribution of data across storage classes:

| Scenario | Monthly Storage Cost |
|---|---:|
| Standard-only | $250.88 |
| Mixed storage classes | $225.25 |
| Estimated monthly savings | $25.63 |
| Estimated annual savings | $307.53 |

These figures are estimates based on Frankfurt regional storage
prices during the project.

The comparison excludes API requests, retrieval fees, transition
fees, monitoring, metadata overhead, early deletion charges,
and data transfer costs.

Actual savings depend on object size, retention periods,
access frequency, and workload characteristics.

## Prerequisites

- AWS account
- AWS CLI v2
- Terraform
- Python
- AWS SSO profile with the required permissions

## Deployment

Configure and authenticate the AWS CLI profile:

```bash
aws configure sso --profile s3-lifecycle
aws sso login --profile s3-lifecycle
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Provision the infrastructure:

```bash
cd infrastructure
terraform init
terraform plan -out=tfplan
terraform apply tfplan
cd ..
```

Generate and ingest the synthetic data:

```bash
python scripts/generate_data.py
python scripts/ingest_data.py
```

The manual storage class and restore demonstrations are separate
from the infrastructure deployment workflow.

## Cleanup

Remove the Inventory configuration before emptying the buckets.

```bash
cd infrastructure
terraform destroy -target=aws_s3_bucket_inventory.lifecycle
```

Empty both project buckets using their actual deployed names.

Then destroy the remaining infrastructure:

```bash
terraform plan -destroy -out=destroy.tfplan
terraform apply destroy.tfplan
terraform state list
```

A total of 13 Terraform-managed resources were successfully
destroyed at the end of the project.

The existing account-level Storage Lens dashboard was preserved.

## Key Learning Outcomes

- Selecting appropriate S3 storage classes
- Designing automated data lifecycle policies
- Managing data retention and expiration
- Configuring intelligent storage tiering
- Understanding archival retrieval workflows
- Configuring inventory reporting
- Understanding account-level storage observability
- Evaluating minimum storage duration charges
- Comparing storage and retrieval costs
- Managing infrastructure as code with Terraform

## Conclusion

Effective cloud storage optimization is not achieved simply
by selecting the cheapest storage class.

It requires aligning storage decisions with data access patterns,
retention requirements, retrieval latency, and operational costs.

## Author

Mehmet Ramazan Ektirir

## License

MIT License
EOF
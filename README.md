# Python DevOps Projects

Hands-on Python and AWS automation exercises covering Excel processing, object-oriented programming, REST APIs, cloud operations with Boto3, and infrastructure as code with Terraform.

## Repository structure

| Folder | Description |
| --- | --- |
| `01. inventory project` | Reads Excel inventory data, aggregates by supplier, and writes calculated totals. |
| `02. class project` | Simple OOP models (`User`, `Post`) and object usage examples. |
| `03. Api request` | Calls the GitLab REST API and lists public projects. |
| `04. AWS Boto3 projects` | EC2/EKS status checks, EBS snapshot backup and restore, website health monitoring with SSH/Docker recovery, plus Terraform for EC2 and EKS. |

## Technologies and tools

**Language and libraries**

- Python 3
- [openpyxl](https://openpyxl.readthedocs.io/) — Excel workbooks
- [requests](https://requests.readthedocs.io/) — HTTP / GitLab API
- [boto3](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html) — AWS SDK (EC2, EBS, EKS)
- [paramiko](https://www.paramiko.org/) — SSH to EC2
- [schedule](https://schedule.readthedocs.io/) — periodic jobs
- keyboard — non-blocking quit handling
- smtplib — email notifications (standard library)

**Cloud and infrastructure**

- AWS EC2, EBS snapshots, VPC, EKS
- Terraform (`hashicorp/aws`), [terraform-aws-modules/vpc](https://registry.terraform.io/modules/terraform-aws-modules/vpc/aws), [terraform-aws-modules/eks](https://registry.terraform.io/modules/terraform-aws-modules/eks/aws)
- Kubernetes (nginx Deployment / LoadBalancer Service)
- Docker (application container restart over SSH)

**Environment**

- Python virtualenv (`.venv`)
- AWS CLI credentials (`eu-west-3` / `eu-central-1` in scripts)
- GitLab (source control and REST API)

## Prerequisites

- Python 3.10+
- AWS account and configured credentials (`aws configure` or environment variables)
- Terraform (for `TF-ec2-proj` and `TF-eks cluster`)
- Optional: email credentials in `EMAIL_ADDR` / `EMAIL_PASS` for website monitoring

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows Git Bash
pip install openpyxl requests boto3 paramiko schedule keyboard
```

Run a script from its folder, for example:

```bash
python "03. Api request/main.py"
```

Terraform:

```bash
cd "04. AWS Boto3 projects/TF-ec2-proj"
terraform init
terraform plan
```

## Notes

Do not commit `.tfvars`, Terraform state, SSH keys, or AWS credentials. Copy variable files locally and keep secrets out of Git.

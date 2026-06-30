# ☁️ AWS S3 File Manager

A cloud-native file management application built using **Python Flask**, **Amazon S3**, **AWS IAM**, and **Amazon EC2**. The application enables users to upload files through a web interface and securely stores them in an Amazon S3 bucket using the AWS SDK for Python (Boto3).

This project demonstrates practical cloud engineering concepts including AWS resource provisioning, IAM security, Linux server management, Git version control, and web application deployment.

---

## 📌 Project Overview

The application provides a simple web interface where users can:

- Upload files directly to Amazon S3
- View uploaded files stored in the S3 bucket
- Access cloud storage through a Flask application
- Securely authenticate using AWS IAM credentials
- Deploy and run on an AWS EC2 Ubuntu instance

This project was built to gain hands-on experience with AWS cloud services and demonstrate end-to-end cloud application deployment.

---

# 🏗️ Architecture

```
                User
                  │
                  ▼
        Web Browser (HTTP)
                  │
                  ▼
          Flask Application
          (Amazon EC2 Ubuntu)
                  │
          AWS SDK (Boto3)
                  │
                  ▼
          Amazon S3 Bucket
                  │
          Object Storage
```

---

# 🚀 Features

- Secure file upload to Amazon S3
- Display uploaded files
- Python Flask web application
- AWS SDK (Boto3) integration
- IAM User authentication
- Hosted on Amazon EC2
- Git version control
- GitHub project management
- Linux command-line deployment

---

# 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Cloud | AWS |
| Compute | Amazon EC2 |
| Storage | Amazon S3 |
| Security | AWS IAM |
| Programming | Python 3 |
| Framework | Flask |
| SDK | Boto3 |
| Operating System | Ubuntu Linux |
| Version Control | Git |
| Repository | GitHub |

---

# 📂 Project Structure

```
aws-infrastructure-deployment
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates
│   └── index.html
│
├── static
│
└── uploads
```

---

# ⚙️ AWS Services Used

### Amazon EC2

- Hosted Flask application
- Ubuntu Linux Server
- Security Group configuration
- SSH Remote Access

---

### Amazon S3

- Object storage
- File upload
- File listing
- Cloud storage management

---

### AWS IAM

- IAM User
- Programmatic Access
- Least Privilege Permissions
- AWS Credentials

---

# 📦 Installation

## Clone Repository

```bash
git clone https://github.com/gentemsandeep/aws-infrastructure-deployment.git

cd aws-infrastructure-deployment
```

---

## Create Virtual Environment

```bash
python3 -m venv venv
```

Activate environment

Linux

```bash
source venv/bin/activate
```

Windows

```powershell
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure AWS Credentials

```bash
aws configure
```

Provide

- AWS Access Key
- AWS Secret Key
- Region
- Output format

---

## Run Application

```bash
python app.py
```

Application runs on

```
http://localhost:5000
```

---

# 🔒 Security

This repository **does not include**

- AWS Access Keys
- Secret Access Keys
- IAM Credentials
- Private Keys (.pem)
- Environment Secrets

Sensitive files are excluded using `.gitignore`.

---

# 📸 Application Preview

## Home Page

- Upload files
- View uploaded files
- Cloud storage interface

```

---

# 🎯 Learning Outcomes

Through this project I gained practical experience with:

- AWS Cloud Fundamentals
- Amazon EC2
- Amazon S3
- IAM Security
- Python Flask Development
- AWS SDK (Boto3)
- Linux Administration
- Git & GitHub
- Cloud Application Deployment

---

# 🚀 Future Improvements

- Delete files from S3
- Download files
- Search uploaded files
- File metadata
- CloudWatch logging
- IAM Roles instead of Access Keys
- Docker containerization
- Nginx Reverse Proxy
- Gunicorn Deployment
- HTTPS using SSL
- CI/CD using GitHub Actions
- Infrastructure as Code using Terraform

---

- Integrated Amazon S3 object storage with a Py

# 📚 Skills Demonstrated

- AWS Cloud
- EC2
- S3
- IAM
- Python
- Flask
- Boto3
- Linux
- Git
- GitHub
- Cloud Deployment

---

## ⭐ If you found this project useful, consider giving it a Star!

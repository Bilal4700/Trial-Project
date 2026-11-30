
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }

  backend "local" {
    path = "/var/lib/jenkins/deployment/state/terraform.tfstate"
  }
}

provider "aws" {
  region = var.aws_region
}

resource "aws_key_pair" "jenkins_key" {
  key_name   = "ensf519-jenkins-deployment-key"
  public_key = file(var.public_key_path)
}

resource "aws_instance" "app_server" {
  ami                    = var.ami_id
  instance_type          = var.instance_type
  subnet_id              = var.subnet_id
  vpc_security_group_ids = [var.security_group_id]

  associate_public_ip_address = true

  key_name = aws_key_pair.jenkins_key.key_name

  root_block_device {
    volume_size           = 30
    volume_type           = "gp3"
    encrypted             = true
    delete_on_termination = true
  }

  metadata_options {
    http_tokens = "required"
  }

  tags = {
    Name    = "Application-Server"
    Project = "ENSF519-Final-Project"
    Managed = "Terraform"
  }
}

resource "aws_eip" "app_server_ip" {
  domain = "vpc"

  tags = {
    Name    = "Application-Static-IP"
    Project = "ENSF519-Final-Project"
    Managed = "Terraform"
  }
}

resource "aws_eip_association" "app_server_ip_association" {
  instance_id   = aws_instance.app_server.id
  allocation_id = aws_eip.app_server_ip.id
}

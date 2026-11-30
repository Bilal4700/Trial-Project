variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-2"
}

variable "ami_id" {
  description = "Ubuntu AMI ID"
  type        = string
}

variable "instance_type" {
  description = "Application server instance type"
  type        = string
  default     = "t3.medium"
}

variable "subnet_id" {
  description = "Subnet for the application server"
  type        = string
}

variable "security_group_id" {
  description = "Existing security group"
  type        = string
  default     = "sg-0f29079c58ecf4df1"
}

variable "public_key_path" {
  description = "Jenkins SSH public key"
  type        = string
  default     = "/var/lib/jenkins/.ssh/id_rsa.pub"
}
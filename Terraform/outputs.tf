output "instance_id" {
  description = "Application server instance ID"
  value       = aws_instance.app_server.id
}

output "public_ip" {
  description = "Application server public IP"
  value       = aws_instance.app_server.public_ip
}

output "private_ip" {
  description = "Application server private IP"
  value       = aws_instance.app_server.private_ip
}
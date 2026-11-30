output "instance_id" {
  description = "Application server instance ID"
  value       = aws_instance.app_server.id
}

output "public_ip" {
  description = "Application server static public IP"
  value       = aws_eip.app_server_ip.public_ip
}

output "private_ip" {
  description = "Application server private IP"
  value       = aws_instance.app_server.private_ip
}
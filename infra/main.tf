terraform {
  required_version = ">= 1.5"
}
locals {
  platforms = ["healthcare", "telecom", "banking", "warehouse"]
}
output "reference_platforms" {
  value = local.platforms
}
# Provider-free validation scaffold. No cloud resources or apply required.

# Local development
Install free Python 3.11+ and Git for Windows. Clone the repository and run `powershell -File scripts/setup.ps1` from its root. The script creates a local virtual environment and runs existing tests. No cloud credentials are needed.
For Terraform, install the free CLI and run `terraform -chdir=infra init -backend=false`, then `terraform -chdir=infra validate`. Do not apply cloud infrastructure.
If Python is not found, check PATH. If PowerShell policy blocks the script, review the script and run its commands individually. If tests fail, inspect the traceback before changing data or code.
Architecture decision: use standard-library baselines before adding heavier Spark, Kafka and orchestration dependencies. Windows may require WSL2 for Airflow and Kafka. Commercial cloud features remain reference-only.

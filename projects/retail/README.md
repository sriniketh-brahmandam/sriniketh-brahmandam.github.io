# Retail ETL — local prototype
Personal project, not professional employment or an AWS deployment.

Run from the repository root in Windows PowerShell with Python 3.11+:
```powershell
python projects/retail/pipeline.py
python -m unittest discover -s tests
```
Synthetic CSV → validated typed records → SQLite → SQL category revenue.
Currency is represented in integer cents. Reloads replace the previous dataset in a transaction. Duplicate order IDs fail the primary-key constraint. This baseline uses only the Python standard library. Local S3 simulation and Parquet layers are planned, not implemented.

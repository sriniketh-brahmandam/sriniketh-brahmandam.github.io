# Healthcare ingestion baseline
Independent synthetic demonstration. No real PHI, cloud credentials or compliance certification.
Business goal: maintain a current resource inventory and reconcile patient relationships.
Local architecture: synthetic JSON → validation → transactional SQLite upsert → aggregate JSON.
AWS reference: FHIR API → S3 raw → Glue/Spark → curated Parquet → SQL; Lambda triggers, IAM and CloudWatch. These services are not implemented yet.
Run from repository root: python -m projects.healthcare.pipeline
Test: python -m unittest discover -s tests
Data dictionary: resourceType identifies entity; id is synthetic key; meta.lastUpdated is source version timestamp; subject or participant identifies patient. Fixtures are simplified FHIR-shaped examples, not fully conformant FHIR resources.
Incremental semantics: per-key timestamp comparison, not source API watermark. Equal timestamps are ignored. No deletes. Transaction rolls back on orphan reference. Logs contain aggregate counts only.
Exercise: replay input, change a timestamp, inject an orphan, inspect rollback. Advanced: implement source watermark with overlap and version conflict handling.
Interview: Why use upsert? To make repeated delivery safe. Why not claim exactly-once? Source delivery and sink commits are not coordinated. Why restrict logs? To reduce exposure of sensitive fields.
Troubleshooting: missing references require source correction or staged dependency resolution. Invalid timestamps fail ingestion. SQLite locking requires serialized writers.
Pending: REST/OAuth/JWT, full FHIR validation, Moto, Spark, Parquet, Airflow, dashboard, performance and integration testing.

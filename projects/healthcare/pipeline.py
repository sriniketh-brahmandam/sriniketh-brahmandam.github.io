"""Synthetic FHIR subset ingestion; transactional local SQLite baseline."""
import json
import sqlite3
import logging
from datetime import datetime
from pathlib import Path

TYPES = {"Patient", "MedicationRequest", "Appointment", "CarePlan"}
def run(source, database):
    records = json.loads(Path(source).read_text(encoding="utf-8"))
    if not isinstance(records, list):
        raise ValueError("Expected resource list")
    with sqlite3.connect(database) as db:
        db.execute("CREATE TABLE IF NOT EXISTS resources (kind TEXT, id TEXT, updated TEXT, patient TEXT, PRIMARY KEY(kind,id))")
        accepted = 0
        for r in records:
            kind, ident = r["resourceType"], r["id"]
            if kind not in TYPES or not isinstance(ident, str) or not ident:
                raise ValueError("Invalid resource identity")
            stamp = datetime.fromisoformat(r["meta"]["lastUpdated"].replace("Z", "+00:00"))
            if stamp.utcoffset() is None:
                raise ValueError("Timezone required")
            from datetime import timezone
            updated = stamp.astimezone(timezone.utc).isoformat(timespec="microseconds")
            patient = r.get("subject", {}).get("reference")
            if kind == "Appointment":
                patient = next((p["actor"]["reference"] for p in r.get("participant", []) if p.get("actor", {}).get("reference", "").startswith("Patient/")), None)
            if kind != "Patient" and (not patient or not patient.startswith("Patient/")):
                raise ValueError("Missing patient reference")
            cursor = db.execute("INSERT INTO resources VALUES (?,?,?,?) ON CONFLICT(kind,id) DO UPDATE SET updated=excluded.updated, patient=excluded.patient WHERE excluded.updated > resources.updated", (kind,ident,updated,patient))
            accepted += cursor.rowcount
        orphan = db.execute("SELECT COUNT(*) FROM resources r WHERE r.kind != 'Patient' AND NOT EXISTS (SELECT 1 FROM resources p WHERE p.kind='Patient' AND 'Patient/' || p.id=r.patient)").fetchone()[0]
        if orphan:
            raise ValueError("Unresolved patient references")
        counts = dict(db.execute("SELECT kind, COUNT(*) FROM resources GROUP BY kind"))
        result = {"input":len(records),"changed":accepted,"unchanged":len(records)-accepted,"resource_counts":counts,"orphans":orphan}
    logging.info("FHIR ingestion summary: %s", result)
    return result

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default=str(Path(__file__).with_name("synthetic.json")))
    parser.add_argument("--database", default="healthcare.db")
    parser.add_argument("--output", default="healthcare-summary.json")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO)
    Path(args.output).write_text(json.dumps(run(args.source,args.database),indent=2),encoding="utf-8")

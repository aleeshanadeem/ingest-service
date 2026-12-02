# Northwind Logistics — Data Ingestion Service

Clonable, tested Python 3.13 data ingestion service foundation for Northwind Logistics.

## Architecture Flow

```text
Environment Variables (.env / OS) ──▶ Pydantic Settings Validation ──▶ CLI Entrypoint (`ingest`)
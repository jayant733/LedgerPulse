# Seed & Reference Data

## Contents

- `O2C_Master_Dataset.xlsx`: Combined synthetic workbook containing sample records for customers, SKUs, orders, invoices, AR aging entries, payments, disputes, dunning logs, inventory movements, fraud checks, credit decisions, and policy rules.

## Loading Data

From the `backend/` directory:

```bash
python seed_data/rich_seed.py
```

`rich_seed.py` initializes the database schema, seeds synthetic INR B2B records for local testing, and rebuilds the ChromaDB embeddings index.

# OrderToCash (O2C Agent)

End-to-end Order-to-Cash automation platform with a FastAPI backend, Celery background workers, ML risk/forecasting models, and a React operations & customer portal.

Author: Jayant Sharma

## Stack

- **Backend:** FastAPI, PostgreSQL (`asyncpg`), Redis, Celery, ChromaDB
- **ML & NLP:** GLiNER (NER), SentenceTransformers (`all-MiniLM-L6-v2`), XGBoost, scikit-learn (Isolation Forest & K-Means), Prophet, Groq LLaMA
- **Frontend:** React 19, Vite, React Query, Zustand, Recharts

## Prerequisites

- Python 3.10+ (tested on 3.12 / 3.13)
- Node.js 18+ and npm
- PostgreSQL 14+
- Redis

## Setup

### 1. Clone

```bash
git clone https://github.com/jayant733/OrderToCash.git
cd OrderToCash
```

### 2. PostgreSQL

Create a database and user (or adjust `backend/.env` to match your local setup):

```sql
CREATE USER o2c_admin WITH PASSWORD 'changeme';
CREATE DATABASE o2c_agent OWNER o2c_admin;
```

### 3. Backend

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate

pip install -r backend/requirements.txt
cp backend/.env.example backend/.env
```

Edit `backend/.env` with your PostgreSQL credentials, `GROQ_API_KEY`, `JWT_SECRET_KEY`, and SMTP settings if testing outbound emails.

Seed the database from `backend/`:

```bash
cd backend
python seed_data/rich_seed.py
```

> Note: Development staff accounts (`admin/admin123`, `controller/ctrl123`, `inventory_manager/inv123`) are seeded only when `APP_ENV=development`. Set `APP_ENV=production` to skip demo users.

### 4. Frontend

```bash
cd frontend
npm install
```

## Running Locally

Start the three services in separate terminals:

1. **API server** (from `backend/`):
   ```bash
   uvicorn main:app --reload --port 8000
   ```
2. **Celery worker** (from `backend/`):
   ```bash
   # Windows
   celery -A workers.celery_worker.celery_app worker --loglevel=info --pool=solo
   # Linux/macOS
   celery -A workers.celery_worker.celery_app worker --loglevel=info
   ```
3. **Frontend** (from `frontend/`):
   ```bash
   npm run dev
   ```

The UI runs at `http://localhost:5173` and the API at `http://localhost:8000`.

## Modules

- **Order Intake & Email Pipeline:** Polls Gmail or accepts direct/portal orders, extracts line items with GLiNER/LLaMA, and routes through policy checks.
- **Credit, Fraud & HITL:** Evaluates orders with XGBoost models, Isolation Forest anomaly detection, and SOX/credit human-in-the-loop approval queues.
- **Invoicing & AR Ledger:** Generates GST-compliant PDF invoices (`reportlab`), tracks aging buckets, and handles cash application via semantic matching.
- **Collections & Disputes:** Automated dunning workflows segmented by K-Means customer profiles, plus customer dispute intake and resolution.
- **Inventory & Purchase Orders:** Tracks on-hand/reserved/incoming stock, demand forecasting, reorder alerts, and PO receiving.
- **Customer Portal:** Separate JWT-authenticated portal for customer registration/KYC, order placement, invoice downloads, payments, and disputes.

## Tests

From the repo root:

```bash
python -m pytest backend/tests -q
```

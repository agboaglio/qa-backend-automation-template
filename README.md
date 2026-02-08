# QA Backend Automation Template (Python + Pytest + Spanner + Locust)

A public, pragmatic template showcasing **QA Automation judgment focused on backend**:
- **API testing** with Pytest (defensive assertions, fixtures, env config)
- **Data validation** against **Google Cloud Spanner** (no heavy mocking; skips when not configured)
- **Performance / load testing** with Locust (minimal but real)

> Goal: demonstrate **testing practices**, reliability, and clarity.  
> This is **not** a product repo. No sample app. No overengineering.

---

## Project layout

- `src/core/` settings + lightweight HTTP client
- `src/clients/` API wrappers (QA-style client, not an enterprise SDK)
- `src/db/` Spanner client for validations
- `tests/api/` API tests
- `tests/data/` data validation tests
- `perf/` Locust

---

## Requirements

- Python 3.11+
- (Optional) GCP Spanner access + auth (ADC)

---

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
cp config/env.example .env

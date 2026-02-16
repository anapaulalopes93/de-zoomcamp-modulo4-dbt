# Data Engineering Zoomcamp 2026 — Module 4 (Analytics Engineering) — dbt + DuckDB

Solução do Homework 4 do Data Engineering Zoomcamp (Module 4), usando **dbt Core + DuckDB (local)**.

## O que está aqui
- `taxi_rides_ny/` — projeto dbt
- `docs/homework_answers.md` — respostas Q1–Q6
- `docs/queries.sql` — queries usadas
- `profiles/profiles.yml.example` — exemplo de profile (não contém dados locais)
- `requirements.txt` — dependências mínimas

## Como reproduzir
### 1) Criar ambiente
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

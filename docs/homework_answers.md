# Homework 4 — Analytics Engineering (dbt)

Projeto executado com DuckDB local e dbt Core.

## QUESTÃO 1
**int_trips_unioned only**

## QUESTÃO 2
**dbt will fail the test, returning a non-zero exit code**

## QUESTÃO 3
```bash
nano requirements.txt
```
`COUNT(*) FROM prod.fct_monthly_zone_revenue` = **12184**

## QUESTÃO 4
Maior receita (Green, 2020): **East Harlem North** — **1816838.150**

## QUESTÃO 5
Total trips Green em Outubro/2019: **384624**

## QUESTÃO 6
`COUNT(*) FROM prod.stg_fhv_tripdata` (FHV 2019, `dispatching_base_num IS NOT NULL`) = **43244693**

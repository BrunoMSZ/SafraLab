# Safra Lab

Open-data pipeline and analytics on how rainfall and temperature relate to
crop yield in Brazil.

**Status:** in progress. Ingestion for the first data source is under development.

## Question

How do rainfall and temperature relate to soybean and corn yield,
by state and crop season (*safra*), in Brazil?

## Data sources

| Source | What it provides |
|---|---|
| INMET | Historical weather by station (rainfall, temperature) |
| IBGE SIDRA | Planted area, production and yield |
| CONAB | Historical series of crop seasons by state |

## Architecture (planned)

```
sources -> bronze (raw) -> silver (clean) -> gold (analytics model) -> dashboard
```

## Project structure

```
safralab/
├── src/
│   ├── ingestion/   # one module per data source
│   ├── transform/   # bronze -> silver -> gold
│   └── quality/     # data validation checks
├── tests/
└── notebooks/       # exploration
```

## Getting started

```bash
git clone <repo-url>
cd safralab
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Roadmap

- [x] Repository and project structure
- [ ] Ingestion: INMET
- [ ] Ingestion: IBGE SIDRA and CONAB
- [ ] Silver layer with data quality checks
- [ ] Gold layer (dimensional model)
- [ ] Interactive dashboard

## Author

Bruno. [LinkedIn]()
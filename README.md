# AAVAIL 30-Day Revenue Forecasting & Production ML Deployment Pipeline

End-to-end machine learning workflow for ingesting AAVAIL transaction logs, forecasting 30-day revenue per market (`all` or individual countries), monitoring drift, and serving predictions through a containerized Flask REST API.

## Peer Review Checklist Mapping

| Evaluation Question | Location / Verification Command |
| :--- | :--- |
| **API unit tests** | `unittests/test_api.py` |
| **Model unit tests** | `unittests/test_model.py` |
| **Logging unit tests** | `unittests/test_logger.py` |
| **Single test runner script** | `python run-tests.py` |
| **Performance / drift monitoring** | `src/monitoring.py` & `GET /monitoring` |
| **Test vs. Prod isolation** | `test=True` routes artifacts to `models/test/` and `logs/test-*.log` |
| **API country & combined predictions** | `app.py` (`POST /predict` with `country="all"` or `"United Kingdom"`) |
| **Automated data ingestion** | `src/data_ingestion.py` (`fetch_data`, `fetch_ts`) |
| **Multiple models compared** | `notebooks/02_model_comparison.ipynb` |
| **EDA with visualizations** | `notebooks/01_eda_investigation.ipynb` |
| **Working Docker container** | `Dockerfile` (`docker build -t aavail-api . && docker run -p 8080:8080 aavail-api`) |
| **Baseline vs. final model plot** | `notebooks/02_model_comparison.ipynb` |

## Quick Start

```bash
pip install -r requirements.txt
python run-tests.py
python app.py
```

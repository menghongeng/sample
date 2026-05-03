# EV Battery Backend - Cloud Run

Small Python Flask backend for Google Cloud Run.

## Local run

```bash
pip install -r requirements.txt
python app.py
```

Open:

```text
http://localhost:8080
```

## Test predict endpoint

```bash
curl -X POST http://localhost:8080/predict \
  -H "Content-Type: application/json" \
  -d '{"soc_start": 90, "soc_end": 15, "fast_charge": true}'
```

## GitHub + Cloud Build

Create a Cloud Build trigger that uses:

```text
/cloudbuild.yaml
```

Push to main. Cloud Build will build the Docker image and deploy to Cloud Run.

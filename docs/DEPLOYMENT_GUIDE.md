# Deployment Guide

## Local deployment
1. Ensure Python 3.11+ is available.
2. Create a virtual environment.
3. Install requirements: `pip install -r requirements.txt`
4. Run tests: `python -m pytest -q`
5. Generate evidence: `python generate_evidence.py`

## Docker deployment
A minimal Dockerfile can be used to package the runtime:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt
CMD ["python", "generate_evidence.py"]
```

## Railway deployment
Use the repository root as the deployment context and install the Python requirements during build. The runtime is self-contained and does not require external services for local certification.

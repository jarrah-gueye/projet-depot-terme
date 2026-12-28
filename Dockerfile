FROM python:3.12-slim
WORKDIR /app
COPY artifacts/requirements-api.txt .
RUN pip install --no-cache-dir -r requirements-api.txt
COPY api api
COPY artifacts artifacts
CMD ["sh", "-c", "uvicorn main:app --app-dir api --host 0.0.0.0 --port ${PORT:-8000}"]

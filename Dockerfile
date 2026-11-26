FROM python:3.8.5-slim-buster

WORKDIR /app

# .dockerignore keeps .env, .git, logs and artifacts out of the image.
# Secrets are provided at runtime via environment variables (see .github/workflows/aws.yaml).
COPY . /app

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python3", "app.py"]

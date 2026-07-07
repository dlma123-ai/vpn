FROM python:3.11-slim
WORKDIR /usr/src/app

# system deps (if needed)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
  && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PORT=3000
EXPOSE 3000

CMD ["gunicorn", "--bind", "0.0.0.0:3000", "app:app", "--workers", "2"]

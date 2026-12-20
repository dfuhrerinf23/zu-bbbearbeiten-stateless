FROM python:3.11-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py helper.py database.py ./
COPY templates/ ./templates/

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "1", "main:app"]

LABEL org.opencontainers.image.source https://github.com/dfuhrerinf23/zu-bbbearbeiten-stateless

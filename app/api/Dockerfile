FROM python:3.12-slim

WORKDIR /srv
COPY app/api/requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

COPY app/api /srv
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

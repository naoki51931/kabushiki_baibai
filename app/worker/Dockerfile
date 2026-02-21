FROM python:3.12-slim

WORKDIR /srv
COPY app/worker/requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

COPY app/worker /srv
CMD ["celery", "-A", "celery_app.celery_app", "worker", "--loglevel=INFO"]

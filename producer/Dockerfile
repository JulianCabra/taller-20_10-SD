FROM python:3.10-slim

WORKDIR /app
COPY producer.py .
RUN pip install pika

CMD ["python", "-u", "producer.py"]

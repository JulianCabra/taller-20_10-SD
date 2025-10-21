import pika
import random
import json
import os
import time
import sys

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
RABBITMQ_USER = os.getenv("RABBITMQ_USER", "user")
RABBITMQ_PASS = os.getenv("RABBITMQ_PASS", "pass")

credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASS)

connection = None
for intento in range(10):
    try:
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(host=RABBITMQ_HOST, credentials=credentials)
        )
        print("[✔] Producer conectado a RabbitMQ")
        break
    except pika.exceptions.AMQPConnectionError:
        print(f"[!] Producer no pudo conectar (intento {intento+1}/10), reintentando...")
        time.sleep(5)
else:
    print("[✖] Producer no logró conectarse a RabbitMQ después de varios intentos")
    sys.exit(1)

channel = connection.channel()
channel.queue_declare(queue='tareas_distribuidas', durable=True)

for i in range(1, 11):
    complejidad = random.randint(1, 5)
    tarea = {"id": i, "complejidad": complejidad}
    
    channel.basic_publish(
        exchange='',
        routing_key='tareas_distribuidas',
        body=json.dumps(tarea),
        properties=pika.BasicProperties(delivery_mode=2)
    )
    print(f"[x] Enviada tarea: {tarea}")

connection.close()

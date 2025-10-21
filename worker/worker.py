import pika
import json
import time
import os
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
        print("[✔] Worker conectado a RabbitMQ")
        break
    except pika.exceptions.AMQPConnectionError:
        print(f"[!] Worker no pudo conectar (intento {intento+1}/10), reintentando...")
        time.sleep(5)
else:
    print("[✖] Worker no logró conectarse a RabbitMQ después de varios intentos")
    sys.exit(1)

channel = connection.channel()
channel.queue_declare(queue='tareas_distribuidas', durable=True)
channel.basic_qos(prefetch_count=1)

def callback(ch, method, properties, body):
    tarea = json.loads(body)
    print(f"[>] Worker recibió tarea: {tarea}")
    time.sleep(tarea["complejidad"])
    print(f"[✔] Worker completó tarea: {tarea}")
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(queue='tareas_distribuidas', on_message_callback=callback)

print("[*] Esperando tareas...")
channel.start_consuming()

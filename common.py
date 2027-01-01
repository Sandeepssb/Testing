import json, os
from confluent_kafka import Producer, Consumer
from confluent_kafka.admin import AdminClient, NewTopic

BROKER = os.getenv("KAFKA_BROKER", "kafka:9092")
TOPICS = ["order.created", "inventory.reserved", "inventory.failed",
          "payment.success", "payment.failed"]
producer = Producer({"bootstrap.servers": BROKER})

def create_topics():
    admin = AdminClient({"bootstrap.servers": BROKER})
    for f in admin.create_topics([NewTopic(t, 1, 1) for t in TOPICS]).values():
        try:
            f.result()
        except Exception as e:
            if "TOPIC_ALREADY_EXISTS" not in str(e):
                raise

def publish(topic, event):
    producer.produce(topic, key=event["order_id"], value=json.dumps(event))
    producer.flush()
    print(f"SENT {topic} {event}", flush=True)

def consume(group, handlers):
    create_topics()
    consumer = Consumer({"bootstrap.servers": BROKER, "group.id": group,
                         "auto.offset.reset": "earliest"})
    consumer.subscribe(list(handlers))
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            print(msg.error(), flush=True)
            continue
        handlers[msg.topic()](json.loads(msg.value()))

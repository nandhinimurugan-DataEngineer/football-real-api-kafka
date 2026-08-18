import json

from kafka import KafkaConsumer


consumer = KafkaConsumer(
    "football-events",
    bootstrap_servers="localhost:9092",
    group_id="football-consumer-group",
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    value_deserializer=lambda value: json.loads(value.decode("utf-8"))
)


print("Consumer started...")
print("Waiting for football events...")


for message in consumer:

    print("--------------------------------")
    print("Partition:", message.partition)
    print("Offset:", message.offset)
    print("Key:", message.key)
    print("Event:", message.value)
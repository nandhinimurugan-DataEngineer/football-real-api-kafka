import json

from kafka import KafkaProducer


producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda value: json.dumps(value).encode("utf-8")
)


event = {
    "fixture_id": 1602973,
    "minute": 25,
    "team": "Al-Ahli Jeddah",
    "player": "E. Spertsyan",
    "assist": None,
    "event_type": "Goal",
    "detail": "Normal Goal"
}


producer.send(
    "football-events",
    key=str(event["fixture_id"]).encode("utf-8"),
    value=event
)

producer.flush()

print("Event sent successfully!")

producer.close()
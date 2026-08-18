import json

from kafka import KafkaProducer

from events_test import get_fixture_events
from event_transformer import transform_event


fixture_id = 1602973


producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda value: json.dumps(value).encode("utf-8")
)


events = get_fixture_events(fixture_id)

print("Events received from API:", len(events))

sent_count = 0


for raw_event in events:

    clean_event = transform_event(
        fixture_id,
        raw_event
    )

    print("Sending event:")
    print(clean_event)

    producer.send(
        "football-events",
        key=str(fixture_id).encode("utf-8"),
        value=clean_event
    )

    sent_count += 1


producer.flush()

print("Events sent to Kafka:", sent_count)

producer.close()
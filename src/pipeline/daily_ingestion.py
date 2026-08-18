import argparse
import json
import time

from kafka import KafkaProducer

from fixture_discovery import discover_fixtures
from events_test import get_fixture_events
from event_transformer import transform_event
from fixture_repository import save_fixture

parser = argparse.ArgumentParser()

parser.add_argument(
    "--date",
    required=True,
    help="Fixture date in YYYY-MM-DD format"
)

parser.add_argument(
    "--limit",
    type=int,
    default=5,
    help="Maximum number of fixtures to process"
)

args = parser.parse_args()


# --------------------------------
# Kafka Producer
# --------------------------------

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",

    key_serializer=lambda key: str(key).encode("utf-8"),

    value_serializer=lambda value: json.dumps(value).encode("utf-8")
)


# --------------------------------
# Discover Fixtures
# --------------------------------

fixtures = discover_fixtures(args.date)


# --------------------------------
# Filter Completed Fixtures
# --------------------------------

completed_fixtures = [
    fixture
    for fixture in fixtures
    if fixture["fixture"]["status"]["short"] in ("FT", "AET", "PEN")
]


print(
    "Completed fixtures available:",
    len(completed_fixtures)
)


# --------------------------------
# Limit Processing
# --------------------------------

fixtures_to_process = completed_fixtures[:args.limit]


print(
    "Fixtures selected:",
    len(fixtures_to_process)
)


total_events = 0


# --------------------------------
# Process Fixtures
# --------------------------------

for fixture in fixtures_to_process:

    fixture_id = fixture["fixture"]["id"]
    save_fixture(fixture)

    print("Fixture metadata saved to MySQL")

    home_team = fixture["teams"]["home"]["name"]
    away_team = fixture["teams"]["away"]["name"]

    print()
    print("=" * 60)
    print(
        f"Processing fixture {fixture_id}: "
        f"{home_team} vs {away_team}"
    )
    print("=" * 60)


    # Fetch events

    events = get_fixture_events(fixture_id)

    print(
        "Events received:",
        len(events)
    )


    # Transform and send

    for raw_event in events:

        clean_event = transform_event(
            fixture_id,
            raw_event
        )

        producer.send(
            "football-events",
            key=fixture_id,
            value=clean_event
        )

        total_events += 1


    print(
        "Events sent:",
        len(events)
    )


    # Small delay between API calls

    time.sleep(2)


# --------------------------------
# Flush Kafka
# --------------------------------

producer.flush()

producer.close()


print()
print("=" * 60)
print("DAILY INGESTION COMPLETED")
print("Fixtures processed:", len(fixtures_to_process))
print("Total events sent:", total_events)
print("=" * 60)
import json
import mysql.connector

from kafka import KafkaConsumer


# -----------------------------
# Kafka Consumer
# -----------------------------

consumer = KafkaConsumer(
    "football-events",
    bootstrap_servers="localhost:9092",
    group_id="mysql-football-consumer",
    auto_offset_reset="earliest",
    enable_auto_commit=False,

    key_deserializer=lambda key: key.decode("utf-8") if key else None,

    value_deserializer=lambda value: json.loads(
        value.decode("utf-8")
    )
)


# -----------------------------
# MySQL Connection
# -----------------------------

db = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="football_user",
    password="football_password",
    database="football_db"
)

cursor = db.cursor()


# -----------------------------
# Start Consumer
# -----------------------------

print("Kafka → MySQL consumer started...")
print("Waiting for football events...")


for message in consumer:

    event = message.value

    print("--------------------------------")
    print("Partition:", message.partition)
    print("Offset:", message.offset)

    # --------------------------------
    # Skip old messages
    # --------------------------------

    if "event_id" not in event:

        print("Skipping old event - no event_id")

        consumer.commit()

        continue


    print("Event ID:", event["event_id"])
    print("Fixture:", event["fixture_id"])
    print("Minute:", event["minute"])
    print("Team:", event["team"])
    print("Type:", event["event_type"])


    # --------------------------------
    # Insert into MySQL
    # --------------------------------

    sql = """
        INSERT IGNORE INTO football_match_events (
            event_id,
            fixture_id,
            minute,
            team,
            event_type,
            detail,
            player,
            assist_player,
            substitution_in,
            substitution_out
        )
        VALUES (
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s
        )
    """


    values = (
        event["event_id"],
        event["fixture_id"],
        event["minute"],
        event["team"],
        event["event_type"],
        event.get("detail"),
        event.get("player"),
        event.get("assist_player"),
        event.get("substitution_in"),
        event.get("substitution_out")
    )


    cursor.execute(sql, values)

    db.commit()

    consumer.commit()

    print("Saved to MySQL")
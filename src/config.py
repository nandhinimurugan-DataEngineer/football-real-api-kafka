import os

from dotenv import load_dotenv


load_dotenv()


# -----------------------------
# API
# -----------------------------

API_FOOTBALL_KEY = os.getenv("API_FOOTBALL_KEY")

API_BASE_URL = "https://v3.football.api-sports.io"


# -----------------------------
# Kafka
# -----------------------------

KAFKA_BOOTSTRAP_SERVERS = os.getenv(
    "KAFKA_BOOTSTRAP_SERVERS",
    "localhost:9092"
)

KAFKA_TOPIC = os.getenv(
    "KAFKA_TOPIC",
    "football-events"
)

KAFKA_GROUP_ID = os.getenv(
    "KAFKA_GROUP_ID",
    "football-consumer-group"
)


# -----------------------------
# MySQL
# -----------------------------

MYSQL_HOST = os.getenv(
    "MYSQL_HOST",
    "localhost"
)

MYSQL_PORT = int(
    os.getenv(
        "MYSQL_PORT",
        "3307"
    )
)

MYSQL_DATABASE = os.getenv(
    "MYSQL_DATABASE",
    "football_db"
)

MYSQL_USER = os.getenv(
    "MYSQL_USER",
    "football_user"
)

MYSQL_PASSWORD = os.getenv(
    "MYSQL_PASSWORD"
)


# -----------------------------
# Validation
# -----------------------------

if not API_FOOTBALL_KEY:
    raise ValueError(
        "API_FOOTBALL_KEY is not configured"
    )

if not MYSQL_PASSWORD:
    raise ValueError(
        "MYSQL_PASSWORD is not configured"
    )
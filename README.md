# Football Real-Time Data Engineering Pipeline

A Data Engineering project that collects football fixture and match-event data from a REST API, transforms the data using Python, streams the events through Apache Kafka, and stores the processed data in MySQL.

## Tech Stack

- Python
- REST API
- Apache Kafka
- MySQL 8
- Docker
- Docker Compose
- kafka-python
- mysql-connector-python

## Project Flow

```text
Football API
     |
     v
Fixture Discovery
     |
     v
Event Extraction
     |
     v
Event Transformation
     |
     v
Kafka Producer
     |
     v
Kafka Topic: football-events
     |
     v
Kafka Consumer
     |
     v
MySQL
```

## 1. Clone the Project

```powershell
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd football_real_api_kafka
```

## 2. Create Python Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

## 4. Configure Environment

Create `.env` in the project root:

```env
API_FOOTBALL_KEY=YOUR_API_KEY

MYSQL_DATABASE=football_db
MYSQL_USER=football_user
MYSQL_PASSWORD=football_password
MYSQL_ROOT_PASSWORD=root
```

Do not commit `.env` to GitHub.

`.gitignore` should contain:

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

## 5. Start Docker Services

```powershell
docker compose up -d
```

Check:

```powershell
docker compose ps
```

Kafka and MySQL should be running.

## 6. Kafka Topic

List topics:

```powershell
docker exec football-real-kafka kafka-topics --bootstrap-server localhost:29092 --list
```

If `football-events` does not exist:

```powershell
docker exec football-real-kafka kafka-topics --create --bootstrap-server localhost:29092 --topic football-events --partitions 3 --replication-factor 1
```

Check the topic:

```powershell
docker exec football-real-kafka kafka-topics --bootstrap-server localhost:29092 --describe --topic football-events
```

Check offsets:

```powershell
docker exec football-real-kafka kafka-get-offsets --bootstrap-server localhost:29092 --topic football-events
```

## 7. Connect to MySQL

```powershell
docker exec -it football-mysql mysql -ufootball_user -p football_db
```

Enter the password from `.env`.

Check database:

```sql
SELECT DATABASE();
```

## 8. Create Football Events Table

```sql
CREATE TABLE football_match_events (
    event_id VARCHAR(64) NOT NULL,
    fixture_id BIGINT NOT NULL,
    minute INT NOT NULL,
    team VARCHAR(100) NOT NULL,
    event_type VARCHAR(30) NOT NULL,
    detail VARCHAR(100),
    player VARCHAR(100),
    assist_player VARCHAR(100),
    substitution_in VARCHAR(100),
    substitution_out VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (event_id)
);
```

Verify:

```sql
DESCRIBE football_match_events;
```

Check tables:

```sql
SHOW TABLES;
```

Exit:

```sql
exit
```

## 9. Start Kafka → MySQL Consumer

Open Terminal 1:

```powershell
cd D:\football_real_api_kafka
.\.venv\Scripts\Activate.ps1
python -m src.kafka.kafka_to_mysql
```

Keep this terminal running.

Expected:

```text
Kafka → MySQL consumer started...
Waiting for football events...
```

## 10. Discover Fixtures

Open Terminal 2:

```powershell
cd D:\football_real_api_kafka
.\.venv\Scripts\Activate.ps1
python -m src.api.fixture_discovery
```

## 11. Run Daily Ingestion

Example:

```powershell
python -m src.pipeline.daily_ingestion --date 2026-08-17 --limit 5
```

The pipeline:

1. Discovers fixtures
2. Selects completed fixtures
3. Fetches match events
4. Transforms events
5. Generates deterministic event IDs
6. Sends events to Kafka
7. Kafka consumer reads events
8. Events are stored in MySQL

Example:

```text
Fixtures discovered: 146
Completed fixtures available: 138
Fixtures selected: 5

Total events sent: 48
```

## 12. Direct Fixture Test

To process one specific fixture:

```powershell
python -m src.pipeline.api_to_kafka --fixture 1602973
```

## 13. Verify MySQL Data

Connect:

```powershell
docker exec -it football-mysql mysql -ufootball_user -p football_db
```

Total events:

```sql
SELECT COUNT(*) AS total_events
FROM football_match_events;
```

Events by fixture:

```sql
SELECT
    fixture_id,
    COUNT(*) AS event_count
FROM football_match_events
GROUP BY fixture_id
ORDER BY fixture_id;
```

View recent events:

```sql
SELECT *
FROM football_match_events
ORDER BY created_at DESC
LIMIT 10;
```

## 14. Fixture Metadata

The daily ingestion also saves fixture metadata to the project's fixture table.

Check the available tables:

```sql
SHOW TABLES;
```

If `football_fixtures` exists:

```sql
DESCRIBE football_fixtures;

SELECT *
FROM football_fixtures
LIMIT 10;
```

The exact fixture-table schema should match the schema used by the project's fixture repository.

## 15. Stop the Project

Stop the Python consumer:

```text
CTRL + C
```

Stop Docker:

```powershell
docker compose down
```

## 16. Start Again

```powershell
docker compose up -d
```

Terminal 1:

```powershell
.\.venv\Scripts\Activate.ps1
python -m src.kafka.kafka_to_mysql
```

Terminal 2:

```powershell
.\.venv\Scripts\Activate.ps1
python -m src.pipeline.daily_ingestion --date 2026-08-17 --limit 1
```

## 17. Complete Execution Order

```text
1. Clone repository
2. Create .venv
3. Activate .venv
4. Install requirements
5. Create .env
6. Start Docker
7. Create/check Kafka topic
8. Create MySQL tables
9. Start Kafka → MySQL consumer
10. Discover fixtures
11. Run daily ingestion
12. Verify MySQL data
```

## 18. Security

Never upload:

```text
.env
.venv/
__pycache__/
API keys
Passwords
```

## Project Result

```text
REST API
   ↓
Fixture Discovery
   ↓
Event Extraction
   ↓
Python Transformation
   ↓
Kafka Producer
   ↓
football-events
   ↓
Kafka Consumer
   ↓
MySQL
   ↓
football_match_events
```

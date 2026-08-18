import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        port=3307,
        user="football_user",
        password="football_password",
        database="football_db"
    )


def save_fixture(fixture):

    fixture_data = fixture["fixture"]
    teams = fixture["teams"]

    league = fixture.get("league", {})
    venue = fixture_data.get("venue") or {}

    connection = get_connection()
    cursor = connection.cursor()

    sql = """
        INSERT INTO football_fixtures (
            fixture_id,
            fixture_date,
            home_team,
            away_team,
            status,
            league_name,
            country,
            venue
        )
        VALUES (
            %s, %s, %s, %s, %s, %s, %s, %s
        )
        ON DUPLICATE KEY UPDATE
            fixture_date = VALUES(fixture_date),
            home_team = VALUES(home_team),
            away_team = VALUES(away_team),
            status = VALUES(status),
            league_name = VALUES(league_name),
            country = VALUES(country),
            venue = VALUES(venue)
    """

    values = (
        fixture_data["id"],
        fixture_data.get("date"),
        teams["home"]["name"],
        teams["away"]["name"],
        fixture_data["status"]["short"],
        league.get("name"),
        league.get("country"),
        venue.get("name")
    )

    cursor.execute(sql, values)

    connection.commit()

    cursor.close()
    connection.close()
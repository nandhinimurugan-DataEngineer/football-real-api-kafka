import hashlib


def transform_event(fixture_id, event):

    player = event.get("player")
    assist = event.get("assist")

    event_type = event["type"]

    # Build a stable identity for this football event
    event_identity = "|".join([
        str(fixture_id),
        str(event["time"]["elapsed"]),
        str(event["time"].get("extra")),
        str(event["team"].get("id")),
        str(player.get("id") if player else None),
        str(assist.get("id") if assist else None),
        str(event_type),
        str(event["detail"])
    ])

    event_id = hashlib.sha256(
        event_identity.encode("utf-8")
    ).hexdigest()

    transformed_event = {
        "event_id": event_id,
        "fixture_id": fixture_id,
        "minute": event["time"]["elapsed"],
        "team": event["team"]["name"],
        "event_type": event_type,
        "detail": event["detail"],
        "player": player["name"] if player else None,
        "assist_player": None,
        "substitution_in": None,
        "substitution_out": None
    }

    if event_type == "Goal":

        if assist and assist.get("name"):
            transformed_event["assist_player"] = assist["name"]

    elif event_type == "subst":

        transformed_event["substitution_in"] = (
            player["name"] if player else None
        )

        transformed_event["substitution_out"] = (
            assist["name"] if assist else None
        )

    return transformed_event
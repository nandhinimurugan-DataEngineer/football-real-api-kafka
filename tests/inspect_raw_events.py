from events_test import get_fixture_events


fixture_id = 1602973

events = get_fixture_events(fixture_id)

goal_found = False
substitution_found = False


for event in events:

    if event["type"] == "Goal" and not goal_found:

        print("=" * 60)
        print("GOAL RAW EVENT:")
        print(event)

        goal_found = True

    elif event["type"] == "subst" and not substitution_found:

        print("=" * 60)
        print("SUBSTITUTION RAW EVENT:")
        print(event)

        substitution_found = True

    if goal_found and substitution_found:
        break
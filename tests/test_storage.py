from edgeguard.storage import EventStore


def test_event_store_round_trip(tmp_path):
    store = EventStore(tmp_path / "events.db")
    event = {
        "timestamp": "2026-12-31T12:00:00+00:00",
        "score": 5.2,
        "severity": "warning",
        "is_anomaly": True,
        "features": {"rms": 1.2},
    }
    store.add(event)
    assert store.recent() == [event]

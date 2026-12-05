import pytest
from pulseops.database import initialize_database, insert_metrics
from datetime import datetime, timedelta, timezone

@pytest.fixture
def alert_states():
    """Provide fresh alert states for testing"""
    return {
        "cpu": False,
        "memory": False,
        "disk": False
    }

@pytest.fixture
def test_db(tmp_path):
    """Provide an initialized temporary database."""
    db_path = tmp_path / "test.db"

    initialize_database(db_path)

    return db_path

@pytest.fixture
def sample_metrics():
    """Provide sample system measurements."""
    def generate_metrics(n=3):
        start = datetime(2026, 1, 1, 12, 0, 0, tzinfo=timezone.utc)

        return {
            "timestamp": [
                (start + timedelta(seconds=i *5)).isoformat()
                for i in range(n)
            ],
            "cpu_usage": [min(25.0 + 20 * i, 100.0) for i in range(n)],
            "memory_usage": [min(60.0 + 10 * i, 100.0) for i in range(n)],
            "disk_usage": [50.0] * n,
            "cpu_cores": [8] * n
        }
    return generate_metrics

@pytest.fixture
def populated_db(test_db, sample_metrics):
    """Provide a database populated with sample measurements."""

    metrics = sample_metrics(n=3)

    for reading in zip(*metrics.values(), strict=True):
        metric = dict(zip(metrics.keys(), reading))
        insert_metrics(metric, db_path=test_db)
    return test_db
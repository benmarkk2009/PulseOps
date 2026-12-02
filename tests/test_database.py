import sqlite3

from pulseops.database import (
    initialize_database,
    insert_metrics,
    get_recent_metrics,
    get_system_statistics
)

def test_database_creation(test_db):
    """Verify that the database file exists."""
    assert test_db.exists()

def test_metrics_table_exist(test_db):
    """Verify taht the metrics table exist"""
    connection = sqlite3.connect(test_db)

    result = connection.execute(
        """SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name ='metrics'
    """).fetchone()

    connection.close()

    assert result == ("metrics",)

def test_insert_metrics(test_db):
    """Verify that system metrics are stored correctly."""

    # Arrange
    metrics = {
        "timestamp": "2026-01-01t12:00:00+00:00",
        "cpu_usage": 45.0,
        "memory_usage": 65.0,
        "disk_usage": 50.0,
        "cpu_cores": 8
    }

    # Act
    insert_metrics(metrics, db_path=test_db)

    # Assert
    connection = sqlite3.connect(test_db)

    result = connection.execute(
        """SELECT cpu_usage, memory_usage, disk_usage, cpu_cores
        FROM metrics
    """).fetchall()

    connection.close()

    assert result == [(45.0, 65.0, 50.0, 8)]

def test_insert_multiple_metrics(test_db, sample_metrics):
    """Verify that multiple system metrics are stored correctly"""

    # Arrange
    metrics = sample_metrics(n=15)

    # Act
    for reading in zip(*metrics.values(), strict=True):
        metric = dict(zip(metrics.keys(), reading))
        insert_metrics(metric, db_path=test_db)

    # Assert
    connection = sqlite3.connect(test_db)
    
    result = connection.execute(
        """SELECT COUNT(*)
        FROM metrics
    """).fetchone()
    
    connection.close()

    assert result[0] == len(metrics["timestamp"])
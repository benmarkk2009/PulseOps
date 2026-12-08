import sqlite3
import pytest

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

@pytest.mark.parametrize(
        "limit, expected_count",
        [
          (0, 0),
          (1, 1),
          (2, 2),
          (3, 3),
          (5, 3),
          (100, 3)  
        ]
)
def test_get_recent_metrics_limit(populated_db, limit, expected_count):
    """Verify that retrieval respects the requested record limit."""

    # Act
    recent_metrics = get_recent_metrics(limit=limit, db_path=populated_db)

    # Assert
    assert len(recent_metrics) == expected_count

def test_get_recent_metrics_order(populated_db):
    """Verify that measurements are returned newest first."""

    # Arrange
    limit = 3

    # Act
    recent_metrics = get_recent_metrics(
        limit=limit,
        db_path=populated_db
    )

    timestamps = [
        record[1] for record in recent_metrics
    ]

    # Assert
    assert len(timestamps) == limit
    assert timestamps == sorted(timestamps, reverse=True)

def test_get_recent_metrics_values(
        populated_db, sample_metrics
):
    """Verify the accuracy of the retrieved metrics values."""

    # Arrange
    limit = 3
    expected_metrics = sample_metrics(n=limit)

    # Act
    recent_metrics = get_recent_metrics(
        limit=limit,
        db_path=populated_db
    )

    expected_rows = list(
        zip(*expected_metrics.values(), strict=True)
    )[::-1]

    actual_rows = [
        record[1:] for record in recent_metrics
    ]
    # Assert
    assert expected_rows == actual_rows

def test_get_recent_metrics_empty_database(test_db):
    """Verify that an empty database returns no records."""
    # Arrange
    limit = 5

    # Act
    recent_metrics = get_recent_metrics(
        limit=limit,
        db_path=test_db
        )

    # Assert
    assert recent_metrics == []

def test_get_system_statistics_values(
        populated_db, sample_metrics
):
    """Verify the accuracy of database aggregate statistics."""

    # Arrange
    metrics = sample_metrics(n=3)

    expected_statistics = {
            "average_cpu": (
                sum(metrics["cpu_usage"])/len(metrics["cpu_usage"])
            ),
            "peak_memory": max(metrics["memory_usage"]),
            "minimum_cpu": min(metrics["cpu_usage"]),
            "total_measurements": len(metrics["timestamp"])
    }

    # Act
    statistics = get_system_statistics(
        db_path=populated_db
    )

    # Assert
    assert statistics == expected_statistics

def test_get_system_statistics_empty_database(test_db):
    """Verify aggregate statistics for an empty database."""

    # Arrange
    expected_statistics = {
        "average_cpu": None,
        "peak_memory": None,
        "minimum_cpu": None,
        "total_measurements": 0
    }
    # Act
    statistics = get_system_statistics(
        db_path=test_db
    )

    # Assert
    assert statistics == expected_statistics
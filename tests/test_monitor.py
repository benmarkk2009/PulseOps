from pytest import MonkeyPatch
from pulseops import monitor
from types import SimpleNamespace
from datetime import datetime, timezone
import pytest
from unittest.mock import Mock, call

def test_collect_metrics(monkeypatch: MonkeyPatch):
    """Verify that system metrics are assembled correctly"""

    # Arrange
    expected_metrics = {
        "timestamp": "2026-01-01T12:00:00+00:00",
        "cpu_usage": 25.0,
        "memory_usage": 60.0,
        "disk_usage": 50.0,
        "cpu_cores": 8
    }
    monkeypatch.setattr(
        monitor,
        "get_cpu_usage",
        lambda: 25.0
    )
    monkeypatch.setattr(
        monitor,
        "get_timestamp",
        lambda: "2026-01-01T12:00:00+00:00"
    )
    monkeypatch.setattr(
        monitor,
        "get_memory_usage",
        lambda: 60.0
    )
    monkeypatch.setattr(
        monitor,
        "get_disk_usage",
        lambda: 50.0
    )
    monkeypatch.setattr(
        monitor,
        "get_cpu_cores",
        lambda: 8
    )

    # Act
    actual_metrics = monitor.collect_metrics()

    # Assert
    assert actual_metrics == expected_metrics

def test_get_cpu_usage(monkeypatch: MonkeyPatch):
    """Verify that CPU utilization and sampling interval."""

    # Arrange

    expected_usage = 42.5
    fake_sensor = Mock(return_value=expected_usage)

    monkeypatch.setattr(
        monitor.psutil,
        "cpu_percent",
        fake_sensor
    )

    # Act

    actual_usage = monitor.get_cpu_usage()

    # Assert
    fake_sensor.assert_called_once_with(interval=1)
    assert actual_usage == expected_usage


def test_get_memory_usage(monkeypatch: MonkeyPatch):
    """Verify that memory utilization is returned correctly."""

    # Arrange
    expected_usage = 67.5

    memory = SimpleNamespace(
    percent=expected_usage
    )
    fake_sensor = Mock(return_value=memory)
    
    monkeypatch.setattr(
        monitor.psutil,
        "virtual_memory",
        fake_sensor
    )

    # Act
    actual_usage = monitor.get_memory_usage()

    # Assert
    fake_sensor.assert_called_once_with()
    assert actual_usage == expected_usage

def test_get_disk_usage(monkeypatch: MonkeyPatch):
    """Verify that disk utilization is returned correctly."""

    # Arrange
    expected_usage = 73.5

    disk = SimpleNamespace(
        percent=expected_usage
    )
    fake_sensor = Mock(return_value=disk)

    monkeypatch.setattr(
        monitor.psutil,
        "disk_usage",
        fake_sensor
    )

    # Act
    actual_usage = monitor.get_disk_usage()

    # Assert
    fake_sensor.assert_called_once_with('C:\\')
    assert actual_usage == expected_usage

def test_get_cpu_cores(monkeypatch: MonkeyPatch):
    """Verify that the logical CPU count is returned correctly."""

    # Arrange
    expected_cores = 8
    fake_sensor = Mock(return_value=expected_cores)

    monkeypatch.setattr(
        monitor.psutil,
        "cpu_count",
        fake_sensor
    )

    # Act
    actual_cores = monitor.get_cpu_cores()

    # Assert
    fake_sensor.assert_called_once_with(logical=True)
    assert actual_cores == expected_cores

def test_get_timestamp(monkeypatch: MonkeyPatch):
    """Verify that timestamps are returned in ISO 8601 format."""

    # Arrange
    fixed_time = datetime(
        2026, 1, 1, 12, 0, 0,
        tzinfo=timezone.utc
    )

    expected_timestamp = "2026-01-01T12:00:00+00:00"

    fake_datetime = Mock()
    fake_datetime.now.return_value = fixed_time

    monkeypatch.setattr(
        monitor,
        "datetime",
        fake_datetime
    )

    # Act
    actual_timestamp = monitor.get_timestamp()

    #Assert
    fake_datetime.now.assert_called_once_with(timezone.utc)
    assert actual_timestamp == expected_timestamp

@pytest.mark.parametrize(
    "interval",
    [-10, -1, -0.1, 0]
)
def test_invalid_monitoring_interval(interval):
    """Verify that nonpositive monitoring intervals are rejected."""

    with pytest.raises(
        ValueError,
        match="Monitoring interval must be greater than zero"
    ):
        monitor.start_monitoring(interval)

def test_start_monitoring(monkeypatch: MonkeyPatch, capsys):
    """Verify that monitoring executes and stops gracefully."""

    # Arrange
    initialization_calls = []
    inserted_metrics = []
    sleep_calls = []
    
    metrics = {
        "timestamp": "2026-01-01T12:00:00+00:00",
        "cpu_usage": 25.0,
        "memory_usage": 60.0,
        "disk_usage": 50.0,
        "cpu_cores": 8
    }

    def fake_initialize_database():
        initialization_calls.append(True)
    def fake_insert_metrics(system_metrics):
        inserted_metrics.append(system_metrics)
    def fake_sleep(seconds):
        sleep_calls.append(seconds)
        raise KeyboardInterrupt

    monkeypatch.setattr(
        monitor,
        "initialize_database",
        fake_initialize_database
    )
    monkeypatch.setattr(
        monitor,
        "collect_metrics",
        lambda: metrics
    )
    monkeypatch.setattr(
        monitor,
        "insert_metrics",
        fake_insert_metrics
    )
    monkeypatch.setattr(
        monitor.time,
        "sleep",
        fake_sleep
    )

    # Act
    monitor.start_monitoring(interval=5)

    capture = capsys.readouterr()

    # Assert

    assert initialization_calls == [True]
    assert inserted_metrics == [metrics]
    assert sleep_calls == [5]

    assert str(metrics) in capture.out
    assert "Program stopped by user." in capture.out
    assert "WARNING:" not in capture.out

def test_monitoring_alert_lifecycle(monkeypatch: MonkeyPatch, capsys):
    """Verify alert transitions across multiple iterations."""

    # Arrange
    cpu_readings = [25.0, 90.0, 95.0, 70.0, 30.0]

    metrics_sequence = [
        {
            "timestamp": "2026-01-01T12:00:00+00:00",
            "cpu_usage": cpu_value,
            "memory_usage": 60.0,
            "disk_usage": 50.0,
            "cpu_cores": 8
        }
        for cpu_value in cpu_readings
    ]

    fake_collect_metrics = Mock(
        side_effect=metrics_sequence
    )
    fake_initialize_database = Mock(return_value=None)
    fake_insert_metrics = Mock(return_value=None)
    fake_sleep = Mock(
        side_effect=[
            None,
            None,
            None,
            None,
            KeyboardInterrupt
        ]    
    )
    fake_time = SimpleNamespace(sleep=fake_sleep)


    monkeypatch.setattr(
        monitor,
        "initialize_database",
        fake_initialize_database
    )
    monkeypatch.setattr(
        monitor,
        "collect_metrics",
        fake_collect_metrics
    )
    monkeypatch.setattr(
        monitor,
        "insert_metrics",
        fake_insert_metrics
        )
    monkeypatch.setattr(
        monitor,
        "time",
        fake_time
    )

    # Act

    monitor.start_monitoring(interval=5)
    
    capture = capsys.readouterr()

    # Assert

    fake_initialize_database.assert_called_once_with()

    assert fake_sleep.call_args_list == [call(5)] * 5

    assert fake_insert_metrics.call_args_list == [
        call(metrics) for metrics in metrics_sequence
    ]

    for metrics in metrics_sequence:
        assert str(metrics) in capture.out

    assert capture.out.count(
        "WARNING: HIGH CPU usage detected!"
    ) == 1
    assert capture.out.count(
        "RECOVERY: CPU usage returned to normal."
    ) == 1

    assert capture.out.count("WARNING:") == 1
    assert capture.out.count("RECOVERY:") == 1
    assert "Program stopped by user." in capture.out
    
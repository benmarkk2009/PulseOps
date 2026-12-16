from unittest.mock import Mock
from pytest import MonkeyPatch
from pulseops import report

def test_generate_report(monkeypatch: MonkeyPatch):
    """Verify that system statistics are formatted correctly."""

    # Arrange
    statistics = {
        "average_cpu": 45.1234,
        "peak_memory": 80.5678,
        "minimum_cpu": 25.0,
        "total_measurements": 3
    }

    # Create Mock
    fake_statistics = Mock(
        return_value=statistics
    )
    # Replace dependency
    monkeypatch.setattr(
        report,
        "get_system_statistics",
        fake_statistics
    )

    # Act
    actual_report = report.generate_report()

    # Assert
    fake_statistics.assert_called_once_with()
    assert isinstance(actual_report, str)
    assert "PulseOps System Report" in actual_report
    assert "Average CPU Usage: 45.12%" in actual_report
    assert "Peak Memory Usage: 80.57%" in actual_report
    assert "Minimum CPU Usage: 25.00%" in actual_report
    assert "Total Measurements: 3" in actual_report

def test_generate_empty_report(monkeypatch: MonkeyPatch):
    """Verify report formatting when no measurements exist."""

    # Arrange
    statistics = {
        "average_cpu": 0,
        "peak_memory": 0,
        "minimum_cpu": 0,
        "total_measurements": 0
    }
    # Create Mock
    zero_statistics = Mock(
        return_value=statistics
    )
    # Replace dependency
    monkeypatch.setattr(
        report,
        "get_system_statistics",
        zero_statistics
    )

    # Act
    actual_report = report.generate_report()

    # Assert
    zero_statistics.assert_called_once_with()
    assert isinstance(actual_report, str)
    assert "PulseOps System Report" in actual_report
    assert "Average CPU Usage: 0.00%" in actual_report
    assert "Peak Memory Usage: 0.00%" in actual_report
    assert "Minimum CPU Usage: 0.00%" in actual_report
    assert "Total Measurements: 0" in actual_report   
from pulseops.alerts import check_metric_alert
import pytest

def test_cpu_warning(alert_states):
    """Test that high CPU usage triggers a warning."""

    messages = check_metric_alert(
        "cpu",
        92,
        80,
        alert_states
    )

    assert len(messages) == 1
    assert "WARNING" in messages[0]
    assert alert_states["cpu"] is True

def test_cpu_normal(alert_states):
    """Test that CPU usage is normal"""

    messages = check_metric_alert(
        "cpu",
        35,
        80,
        alert_states
    )

    assert messages == []
    assert alert_states["cpu"] is False

def test_cpu_recovery(alert_states):
    """Test that CPU usage has recovered"""

    alert_states["cpu"] = True

    messages = check_metric_alert(
        "cpu",
        35,
        80,
        alert_states
    )

    assert len(messages) == 1
    assert "RECOVERY" in messages[0]
    assert alert_states["cpu"] is False

def test_duplicate_cpu_warning(alert_states):
    """Test that repeated high cpu usage does not generate duplcicate warnings."""

    first_messages = check_metric_alert(
        "cpu",
        92,
        80,
        alert_states
    )

    second_messages = check_metric_alert(
        "cpu",
        94,
        80,
        alert_states
    )

    assert len(first_messages) == 1
    assert "WARNING" in first_messages[0]

    assert second_messages ==[]
    assert alert_states["cpu"] is True

def test_cpu_full_cycle(alert_states):
    """Tests a complete alert cycle"""

    readings = [35, 92, 94, 40, 95] 

    all_messages =[]

    for reading in readings:
        messages = check_metric_alert(
            "cpu",
            reading,
            80,
            alert_states
        )
        all_messages.extend(messages)

    assert len(all_messages) == 3
    assert "WARNING" in all_messages[0]
    assert "RECOVERY" in all_messages[1]
    assert "WARNING" in all_messages[2]
    assert alert_states ["cpu"] is True

@pytest.mark.parametrize(
    "metric, reading, threshold",
    [
        ("cpu", 92, 80),
        ("memory", 88, 85),
        ("disk", 95, 90)
    ]
)
def test_metric_warning(metric, reading, threshold, alert_states):
    """Test warnings for different system metrics"""

    messages = check_metric_alert(
        metric,
        reading,
        threshold,
        alert_states
    )

    assert len(messages) == 1
    assert "WARNING" in messages[0]
    assert alert_states[metric] is True

@pytest.mark.parametrize(
    "reading, expected_state",
    [
        (79, False),
        (80, False),
        (81, True)
    ]
)
def test_cpu_boundary(reading, expected_state, alert_states):
    """Tests cpu boundary"""

    messages = check_metric_alert(
        "cpu",
        reading,
        80,
        alert_states
    )
    assert alert_states["cpu"] == expected_state
    if expected_state:
        assert len(messages) == 1
        assert "WARNING" in messages[0]
    else:
        assert messages == []
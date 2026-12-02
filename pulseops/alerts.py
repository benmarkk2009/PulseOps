CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 85
DISK_THRESHOLD = 90

def check_metric_alert(metric_name, value, threshold, alert_states):
    """Detect warnings and recoveries for any system metric"""
    messages = []

    if value > threshold:
        if not alert_states[metric_name]:
            messages.append(
                f"WARNING: HIGH {metric_name.upper()} usage detected!"
            )
            alert_states[metric_name] = True
    else:
        if alert_states[metric_name]:
            messages.append(
                f"RECOVERY: {metric_name.upper()} usage returned to normal."
            )
            alert_states[metric_name] = False
    return messages

def check_alerts(metrics):
    """Check system metrics against warning thresholds."""
    alerts = []

    if metrics["cpu_usage"] > CPU_THRESHOLD:
        alerts.append("WARNING: HIGH CPU usage detected!")

    if metrics["memory_usage"] > MEMORY_THRESHOLD:
        alerts.append("WARNING: HIGH MEMORY usage detected!")

    if metrics["disk_usage"] > DISK_THRESHOLD:
        alerts.append("WARNING: HIGH DISK usage detected!")

    return alerts

if __name__ == "__main__":
    alert_states = {
        "cpu": False,
        "memory": False,
        "disk": False
    }

    print("\nTesting generic alert function")
    test_states = {"cpu": False}

    test_values = [45, 92, 94, 70, 95]

    for value in test_values:
        messages = check_metric_alert(
            "cpu",
            value,
            CPU_THRESHOLD,
            test_states
        )

        for message in messages:
            print(messages)
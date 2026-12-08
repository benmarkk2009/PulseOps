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
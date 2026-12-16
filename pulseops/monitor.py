import psutil
from datetime import datetime, timezone
import time
from pulseops.database import insert_metrics, initialize_database
from pulseops.alerts import (
    check_metric_alert,
    CPU_THRESHOLD,
    MEMORY_THRESHOLD,
    DISK_THRESHOLD,
)

def get_cpu_usage():
    """Measure system-wide CPU utilization.

    Returns:
        float: CPU utilization as a percentage from 0 to 100.
    
    Notes:
        Blocks for one second while sampling CPU utilization.
    """
    return psutil.cpu_percent(interval=1)

def get_memory_usage():
    """Measure current system memory utilization.

    Returns:
        float: Memory utilization as a percentage
            between 0 and 100.
    """
    return psutil.virtual_memory().percent

def get_disk_usage():
    """Measure current system disk utilization.

    Returns:
        float: Disk utilization as a percentage
            between 0 and 100.

    Notes:
        Uses a Windows-specific filesystem path.
    """
    return psutil.disk_usage('C:\\').percent

def get_cpu_cores():
    """Return the number of logical CPU cores.

    Returns:
        int or None: Number of logical CPU processor,
            or None if the count cannot be determined.
    """
    return psutil.cpu_count(logical=True)

def get_timestamp():
    """Return the current timestamp in ISO 8601 format.

    Returns:
        str: The current UTC timestamp in ISO 8601 format.
    """
    return datetime.now(timezone.utc).isoformat()  

def collect_metrics():
    """Collect system metrics.

    Returns:
        dict: System measurements containing:
            timestamp (str): ISO 8601 UTC timestamp.
            cpu_usage (float): CPU utilization percentage.
            memory_usage (float): Memory utilization percentage.
            disk_usage (float): Disk utilization percentage.
            cpu_cores (int or None): Logical processor count,
                or None if unavailable.
    """
    
    metrics = {
        "timestamp": get_timestamp(),
        "cpu_usage": get_cpu_usage(),
        "memory_usage": get_memory_usage(),
        "disk_usage": get_disk_usage(),
        "cpu_cores": get_cpu_cores()
    }
    return metrics

def start_monitoring(interval=5):
    """Continuously collect, store, and evaluate system metrics.

    Initialize the database, store system measurements, and
    print metrics and threshold-based warning and recovery
    messages until interrupted by the user.

    Args:
        interval (int or float): Sleep duration in seconds
            between monitoring iterations. Must be positive.
            Defaults to 5.

    Raises:
        ValueError: If interval is less than or equal to zero.

    Notes:
        Each collection includes a one-second CPU sampling
        delay, so the time between stored metric sets may
        exceed interval.

        Handles KeyboardInterrupt to terminate monitoring
        gracefully.
    """
    if interval <= 0:
        raise ValueError("Monitoring interval must be greater than zero")
    try:
        initialize_database()

        alert_states = {
            "cpu": False,
            "memory": False,
            "disk": False
            }

        metric_config = {
            "cpu": ("cpu_usage", CPU_THRESHOLD),
            "memory": ("memory_usage", MEMORY_THRESHOLD),
            "disk": ("disk_usage", DISK_THRESHOLD)
        }

        while True:
            system_metrics = collect_metrics()
            insert_metrics(system_metrics)
            print (system_metrics)

            warnings = []

            for metric_name, (metric_key, threshold) in metric_config.items():
                warnings.extend(
                    check_metric_alert(
                        metric_name,
                        system_metrics[metric_key],
                        threshold,
                        alert_states
                    )
                )

            for warning in warnings:
                print(warning)
            
            time.sleep(interval)
    except KeyboardInterrupt:
        print("Program stopped by user.")

if __name__ == "__main__":
    start_monitoring()

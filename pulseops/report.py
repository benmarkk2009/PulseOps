from pulseops.database import get_system_statistics

def generate_report():
  """Return a formatted summary of system performance."""
  statistics = get_system_statistics()

  report = f"""
  ==========================
    PulseOps System Report
  ==========================
  Average CPU Usage: {statistics['average_cpu']:.2f}%
  Peak Memory Usage: {statistics['peak_memory']:.2f}%
  Minimum CPU Usage: {statistics['minimum_cpu']:.2f}%
  Total Measurements: {statistics['total_measurements']}
  ==========================
  """
  return report

if __name__ == "__main__":
  print(generate_report())
import sqlite3

DATABASE_PATH = "pulseops.db"

def initialize_database(db_path=DATABASE_PATH):
    """Create the PulseOps database and ensure its metrics table exists.

    The table stores timestamped CPU, memory, and disk usage
    measurements, along with the logical processor count.

    Args:
        db_path (str): Path to the SQLite database file.
            Defaults to DATABASE_PATH ("pulseops.db").

    Raises:
        sqlite3.Error: If a database operation fails.

    Notes:
        Creates the database file and metrics table if needed
        without deleting existing measurements.

        Prints a confirmation message after successful
        initialization.
    """
    connection = sqlite3.connect(db_path)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS metrics (
            id INTEGER PRIMARY KEY,
            timestamp TEXT NOT NULL,
            cpu_usage REAL NOT NULL,
            memory_usage REAL NOT NULL,
            disk_usage REAL NOT NULL,
            cpu_cores INTEGER
        );
    """)

    connection.commit()

    print("Database connection successful!")
    connection.close()

def insert_metrics(metrics, db_path=DATABASE_PATH):
    """Insert one system metrics measurement into SQLite.

    Args:
        metrics (dict): System measurements containing:
            timestamp (str): ISO 8601 UTC timestamp.
            cpu_usage (float): CPU utilization percentage.
            memory_usage (float): Memory utilization percentage.
            disk_usage (float): Disk utilization percentage.
            cpu_cores (int or None): Logical processor count.
        db_path (str): Path to the SQLite database file.
            Defaults to DATABASE_PATH ("pulseops.db").

    Raises:
        KeyError: If a required metrics key is missing.
        sqlite3.Error: If a database operation fails.

    Notes:
        Inserts one row into the metrics table and commits
        the transaction to persist the measurement.
    """
    connection = sqlite3.connect(db_path)

    connection.execute("""
        INSERT INTO metrics (
            timestamp,
            cpu_usage,
            memory_usage,
            disk_usage,
            cpu_cores
        )
        VALUES (?, ?, ?, ?, ?)
    """,(
        metrics["timestamp"],
        metrics["cpu_usage"],
        metrics["memory_usage"],
        metrics["disk_usage"],
        metrics["cpu_cores"]
    ))

    connection.commit()
    connection.close()

def get_recent_metrics(limit=5, db_path=DATABASE_PATH):
    """Retrieve the most recent system measurements"""
    connection = sqlite3.connect(db_path)

    rows = connection.execute("""
        SELECT *
        FROM metrics
        ORDER BY timestamp DESC
        LIMIT ?
    """,(limit,)).fetchall()

    connection.close()
    return(rows)

def get_system_statistics(db_path=DATABASE_PATH):
    """Calculate summary statistics from storedmetrics."""
    connection = sqlite3.connect(db_path)

    result = connection.execute("""
        SELECT
            AVG(cpu_usage),
            MAX(memory_usage),
            MIN(cpu_usage),
            COUNT(*)
        FROM metrics
    """).fetchone()

    statistics = {
        "average_cpu": result[0],
        "peak_memory": result[1],
        "minimum_cpu": result[2],
        "total_measurements": result[3]
    }

    connection.close()
    return(statistics)
import sqlite3

DATABASE_PATH = "pulseops.db"

def initialize_database(db_path=DATABASE_PATH):
    """Create and initialize the PulseOps database."""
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
    """Insert a system metrics dictionary into the database."""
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

if __name__ == "__main__":
    from pulseops.monitor import collect_metrics

    initialize_database()

    system_metrics = collect_metrics()
    insert_metrics(system_metrics)
    print("Metrics saved successfully!")

    recent_metrics = get_recent_metrics(limit=5)
    print(recent_metrics)
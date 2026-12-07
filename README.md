# PulseOps — System Monitoring & Operational Analytics

![Python](https://img.shields.io/badge/Python-3.13-blue)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![Pytest](https://img.shields.io/badge/Testing-Pytest-green)
![Tests](https://img.shields.io/badge/Tests-26%20Passing-brightgreen)
![Status](https://img.shields.io/badge/Status-Active%20Development-orange)

## Overview

PulseOps is a Python-based system monitoring and operational analytics application designed to collect, store, analyze, and report system resource utilization.

The project combines real-time system monitoring, historical data storage, statistical analysis, and configurable threshold-based alerting within a modular software architecture.

PulseOps emphasizes software reliability, maintainability, data integrity, automated testing, and professional software engineering practices.

---

## Features

### System Monitoring

- Real-time CPU utilization monitoring
- Memory utilization monitoring
- Disk utilization monitoring
- CPU core detection
- Timestamped system measurements
- Configurable monitoring intervals
- Graceful shutdown handling

### Database Management

- Persistent SQLite data storage
- Historical system metrics
- SQL-based data retrieval
- Aggregate statistical calculations
- Configurable database paths through dependency injection

### Alert Management

- Configurable resource utilization thresholds
- Stateful warning and recovery notifications
- Duplicate alert prevention
- Reusable metric alert functions
- Dictionary-based alert configuration

### Statistical Reporting

- Average CPU utilization
- Minimum CPU utilization
- Peak memory utilization
- Total recorded measurements
- Formatted system reports

### Automated Testing

- Pytest testing framework
- Parameterized tests
- Boundary condition testing
- Alert lifecycle testing
- Reusable test fixtures
- Isolated temporary databases
- Database schema validation
- Single and multiple record insertion testing
- Configurable test data factories
- Dynamic test assertions
- Fixture composition
- Parameterized database retrieval testing
- Chronological ordering validation
- Measurement data integrity testing
- Aggregate statistical accuracy testing
- Empty database edge case testing
- Independent test oracles

---

## Technology Stack

| Technology | Purpose                        |
| ---------- | ------------------------------ |
| Python     | Application development        |
| Psutil     | System resource monitoring     |
| SQLite     | Persistent data storage        |
| SQL        | Data retrieval and aggregation |
| Pytest     | Automated testing              |
| Git        | Version control                |
| GitHub     | Source code management         |
| VS Code    | Development environment        |

---

## Software Architecture

PulseOps follows a modular architecture that separates monitoring, database operations, alert management, reporting, and automated testing.

### Project Structure

```text
PulseOps/
├── pulseops/
│   ├── __init__.py
│   ├── monitor.py
│   ├── database.py
│   ├── alerts.py
│   └── report.py
├── tests/
│   ├── conftest.py
│   ├── test_alerts.py
│   └── test_database.py
├── .gitignore
├── requirements.txt
└── README.md
```

### Module Responsibilities

| Module             | Responsibility                                                            |
| ------------------ | ------------------------------------------------------------------------- |
| `monitor.py`       | System metrics collection and monitoring                                  |
| `database.py`      | Database initialization, storage, retrieval, and statistical calculations |
| `alerts.py`        | Threshold evaluation and alert state management                           |
| `report.py`        | Statistical report generation                                             |
| `conftest.py`      | Shared test fixtures and test data generation                             |
| `test_alerts.py`   | Automated alert validation                                                |
| `test_database.py` | Automated database validation                                             |

### Data Pipeline

```mermaid
flowchart TD
    A[System Resources] --> B[Metrics Collection]
    B --> C[SQLite Database]
    B --> D[Threshold Evaluation]
    C --> E[Statistical Analysis]
    C --> F[Historical Data Retrieval]
    E --> G[System Reports]
    D --> H[Warning and Recovery Alerts]
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/benmarkk2009/PulseOps.git
cd PulseOps
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

## Automated Testing

Run the automated test suite:

```bash
python -m pytest -v
```

### Current Test Results

Last verified: December 6, 2026

| Metric        | Result |
| ------------- | -----: |
| Total Tests   |     26 |
| Passing Tests |     26 |
| Failed Tests  |      0 |
| Pass Rate     |   100% |

Tests use isolated temporary SQLite databases to prevent interference with production monitoring data.

The test data factory generates configurable, deterministic system measurements using Python list comprehensions, argument unpacking, datetime arithmetic, and dictionary transformations.

### Testing Methodologies

- Unit testing
- Database integration testing
- Parameterized testing
- Boundary condition testing
- Test isolation
- Arrange-Act-Assert (AAA)
- Fixture-based test setup
- Factory-based test data generation
- Fixture composition
- Independent test oracles
- Data integrity validation
- Edge case testing

---

## Software Engineering Practices

PulseOps incorporates the following software engineering principles:

- Separation of concerns
- Modular programming
- Dependency injection
- DRY (Don't Repeat Yourself)
- Configurable application components
- Stateful application logic
- Test isolation and independence
- Input validation
- Incremental development
- Code refactoring
- Git version control

---

## Development Roadmap

### Phase 1 — System Monitoring

- [x] System resource collection
- [x] CPU utilization monitoring
- [x] Memory utilization monitoring
- [x] Disk utilization monitoring
- [x] Timestamp generation
- [x] Configurable monitoring intervals
- [x] Continuous monitoring
- [x] Graceful shutdown handling

### Phase 2 — Database Integration

- [x] SQLite database initialization
- [x] Persistent metrics storage
- [x] Historical data retrieval
- [x] Statistical calculations
- [x] Report generation

### Phase 3 — Alert Management

- [x] Resource utilization thresholds
- [x] Warning notifications
- [x] Recovery notifications
- [x] Duplicate alert prevention
- [x] Generic metric alert functions
- [x] Configurable alert architecture

### Phase 4 — Automated Testing

- [x] Pytest integration
- [x] Parameterized testing
- [x] Boundary condition testing
- [x] Alert lifecycle testing
- [x] Reusable fixtures
- [x] Shared fixture configuration
- [x] Database dependency injection
- [x] Temporary database testing
- [x] Database schema validation
- [x] Single-record insertion testing
- [x] Multiple-record insertion testing
- [x] Configurable test data factories
- [x] Fixture composition
- [x] Database retrieval testing
- [x] Statistical accuracy testing

### Proposed Future Enhancements

- [ ] Continuous integration with GitHub Actions
- [ ] Automated test coverage analysis
- [ ] Expanded application documentation
- [ ] Versioned software releases

---

## Learning Objectives

PulseOps was developed as a hands-on programming portfolio project to strengthen practical skills in:

- Python software development
- Object and data manipulation
- Data engineering
- Operational analytics
- SQL and database management
- Software testing
- Software architecture
- Technical problem-solving
- Debugging and troubleshooting
- Version control

## Development Approach

PulseOps is an AI-guided, self-directed learning project.

Development follows a progressive curriculum involving programming exercises, independent coding challenges, debugging, architectural decisions, refactoring, and automated testing.

AI is used as an instructional and code review resource, while the project serves as a practical environment for developing and applying software engineering skills.

The repository documents incremental development, technical progress, and the application of professional software engineering practices.

---

## Project Status

**Active Development**

This repository will be updated incrementally as new features, tests, and engineering improvements are implemented.

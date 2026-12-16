# PulseOps — System Monitoring & Operational Analytics

![Python](https://img.shields.io/badge/Python-3.13-blue)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![Pytest](https://img.shields.io/badge/Testing-Pytest-green)
![Tests](https://img.shields.io/badge/Tests-40%20Passing-brightgreen)
![Coverage](https://img.shields.io/badge/Coverage-95.96%25-brightgreen)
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

- Comprehensive pytest test suite
- Parameterized and boundary condition testing
- Reusable fixtures and deterministic test data factories
- Isolated temporary SQLite databases
- Database schema and data integrity validation
- Dependency mocking and interaction verification
- System resource monitoring tests
- Alert lifecycle and state transition testing
- Exception and input validation testing
- Statistical calculation and report formatting validation
- Statement and branch coverage analysis
- Coverage quality gates

---

## Technology Stack

| Category           | Technology      | Purpose                                      |
| ------------------ | --------------- | -------------------------------------------- |
| Core Development   | `Python 3.13`   | Application development and business logic   |
| System Monitoring  | `psutil`        | System resource collection and monitoring    |
| Database           | `SQLite`        | Persistent system metrics storage            |
| Data Processing    | `SQL`           | Data retrieval and statistical aggregation   |
| Quality Assurance  | `pytest`        | Automated testing and validation             |
| Quality Assurance  | `pytest-cov`    | Statement and branch coverage analysis       |
| Quality Assurance  | `unittest.mock` | Dependency mocking and behavior verification |
| Version Control    | `Git`           | Source code version control                  |
| Repository Hosting | `GitHub`        | Repository management and collaboration      |
| Development Tools  | `VS Code`       | Integrated development environment           |

---

## Software Architecture

PulseOps follows a modular architecture that separates monitoring, database operations, alert management, reporting, and automated testing.

### Project Structure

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
│   ├── test_database.py
│   ├── test_monitor.py
│   └── test_report.py
├── .gitignore
├── requirements.txt
└── README.md
```

### Module Responsibilities

| Category     | Module             | Responsibility                                                     |
| ------------ | ------------------ | ------------------------------------------------------------------ |
| Core         | `monitor.py`       | System metrics collection and continuous monitoring                |
| Core         | `database.py`      | Data persistence, retrieval, and statistical aggregation           |
| Core         | `alerts.py`        | Threshold evaluation and alert state management                    |
| Core         | `report.py`        | Statistical analysis presentation and report formatting            |
| Test Support | `conftest.py`      | Shared fixtures and deterministic test data generation             |
| Testing      | `test_alerts.py`   | Alert thresholds, state transitions, and recovery validation       |
| Testing      | `test_database.py` | Database operations, data integrity, and statistical accuracy      |
| Testing      | `test_monitor.py`  | Metrics collection, dependency interactions, and lifecycle testing |
| Testing      | `test_report.py`   | Report generation, numerical formatting, and edge case validation  |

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

### Platform Compatibility

PulseOps is currently developed and validated on Windows 11.

The disk monitoring implementation currently uses a Windows-specific
filesystem path. Full Linux and macOS runtime compatibility is planned
for a future development milestone.

---

## Testing and Quality Assurance

PulseOps uses `pytest` and `pytest-cov` to validate system monitoring,
database operations, alert lifecycle management, and report generation.

### Current Test Results

Last verified: December 15, 2026

| Metric                       | Result |
| ---------------------------- | -----: |
| Total Tests                  |     40 |
| Passing Tests                |     40 |
| Failed Tests                 |      0 |
| Pass Rate                    |   100% |
| Combined Coverage            | 95.96% |
| Minimum Coverage Requirement |    85% |
| Coverage Quality Gate        | PASSED |

### Test Suite and Coverage

| Module     |  Tests | Combined Coverage |
| ---------- | -----: | ----------------: |
| Alerts     |     11 |              100% |
| Database   |     15 |              100% |
| Monitoring |     12 |               96% |
| Reporting  |      2 |               78% |
| **Total**  | **40** |        **95.96%** |

### Coverage Summary

| Metric     | Covered | Total | Coverage |
| ---------- | ------: | ----: | -------: |
| Statements |      81 |    83 |   97.59% |
| Branches   |      14 |    16 |   87.50% |
| Combined   |      95 |    99 |   95.96% |

### Test Architecture

Tests use isolated temporary SQLite databases to prevent interference
with production monitoring data.

The test data factory generates configurable, deterministic system
measurements using Python list comprehensions, argument unpacking,
datetime arithmetic, and dictionary transformations.

External dependencies, including system sensors, database interactions,
timestamps, and sleep operations, are mocked where appropriate to
ensure deterministic and repeatable test execution.

### Testing Methodologies

- Unit testing
- Database integration testing
- Parameterized testing
- Boundary condition and edge case testing
- Test isolation
- Arrange-Act-Assert (AAA)
- Fixture-based test setup
- Factory-based test data generation
- Fixture composition
- Independent test oracles
- Data integrity validation
- Dependency injection and mocking
- Monkeypatching external dependencies
- Deterministic system metric simulation
- Exception and input validation testing
- Dependency interaction verification
- Controlled infinite loop testing
- Alert lifecycle and state transition testing
- Terminal output capture
- Report formatting validation
- Statement and branch coverage analysis
- Risk-based testing
- Coverage quality gates

### Running Tests

Run the complete test suite:

```bash
python -m pytest
```

Run the test suite with verbose output:

```bash
python -m pytest -v
```

Run tests for an individual module:

```bash
python -m pytest tests/test_monitor.py -v
```

### Coverage Analysis

Generate a statement and branch coverage report:

```bash
python -m pytest --cov=pulseops --cov-branch --cov-report=term-missing
```

### Coverage Quality Gate

PulseOps establishes a minimum combined statement and branch
coverage threshold of 85%.

Run the test suite with coverage enforcement:

```bash
python -m pytest --cov=pulseops --cov-branch --cov-report=term-missing --cov-fail-under=85
```

The quality gate requires:

- All automated tests to pass.
- A minimum combined coverage of 85%.

The test run returns a failing exit status if the coverage
requirement is not satisfied, even if all individual tests pass.

### HTML Coverage Report

Generate an interactive HTML coverage report:

```bash
python -m pytest --cov=pulseops --cov-branch --cov-report=html
```

Open `htmlcov/index.html` in a web browser to inspect
statement coverage, branch coverage, and uncovered lines.

### Known Coverage Limitations

The direct execution entry points in `monitor.py` and `report.py`
are not currently covered by automated tests.

These entry points are intentionally retained for manual execution
and will be considered during future integration and CLI testing.

The project prioritizes meaningful test coverage and software
reliability over achieving 100% coverage solely as a numerical target.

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

### Phase 4 — Software Quality and Automated Testing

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
- [x] Statement coverage analysis
- [x] Branch coverage analysis
- [x] HTML coverage reporting
- [x] Dependency mocking
- [x] Dependency interaction verification
- [x] Exception and input validation testing
- [x] Controlled monitoring loop testing
- [x] Multi-iteration alert lifecycle testing
- [x] Report formatting and edge case testing
- [x] Coverage gap analysis
- [x] Minimum coverage quality gate
- [ ] Professional documentation
- [ ] Type hints and static analysis
- [ ] Code formatting and linting
- [ ] Continuous integration with GitHub Actions

### Proposed Future Enhancements

- [ ] REST API development
- [ ] Advanced operational analytics
- [ ] Anomaly detection
- [ ] Interactive monitoring dashboard
- [ ] Cross-platform compatibility
- [ ] Containerization and deployment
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

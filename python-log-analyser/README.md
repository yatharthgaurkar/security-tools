# Python Authentication Log Analyser

A Python-based tool for analysing SSH authentication logs, identifying login activity, tracking failed authentication attempts, and generating automated reports.

## Overview

This project processes authentication log records to identify successful and failed login events. It extracts usernames, aggregates failed attempts, and highlights accounts with the highest number of failures.

Built as a practical cybersecurity automation project.

## Features

- SSH authentication event classification
- Successful and failed login tracking
- Regex-based username extraction
- Failed-attempt aggregation by username
- Identification of accounts with the most failed attempts
- Automated terminal reporting
- Report export to `report.txt`
- Missing-file error handling

## Project Structure

```text
python-log-analyser/
├── analyser.py
├── sample_auth.log
├── report.txt
└── README.md
```

## Requirements

- Python 3.x
- No external dependencies

## Usage

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate to the project:

```bash
cd security-tools/python-log-analyser
```

Run the analyser:

```bash
python3 analyser.py
```

The application reads `auth.log` from the current directory and generates `report.txt`.

Rename your sample input to `auth.log` before running it, if necessary.

## Example Output

```text
=== AUTHENTICATION REPORT ===
Total events: 5
Failed attempts: 3
Successful attempts: 2

Failed attempts by username:
admin: 2
guest: 1

Most failed attempts: admin (2)
```

## Technical Implementation

| Component | Purpose |
|---|---|
| `pathlib` | File handling |
| `re` | Regex-based parsing |
| Dictionaries | Username aggregation |
| Exception handling | Missing-file handling |
| File I/O | Automated report generation |

## Current Limitations

- Supports a limited set of SSH log formats.
- Does not yet extract source IP addresses.
- Does not perform advanced event correlation.
- Uses simulated authentication logs.
- No graphical interface.

## Planned Development

- Timestamp and source IP extraction
- Improved log-format compatibility
- Severity classification
- Contextual security findings
- Enhanced reporting
- Graphical interface

## Disclaimer

This project is intended for educational purposes and defensive security analysis. It uses simulated authentication logs and does not perform authentication attempts or interact with external systems.

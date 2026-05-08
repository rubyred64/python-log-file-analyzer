Log File Analyzer
=================

A Python command-line tool that analyzes server-style log files and generates a summary report.

The tool reads a log file, validates each line, counts severity levels, identifies malformed lines, finds the most common error message, and saves a timestamped analysis report.

Features
--------

- Reads server-style log files
- Parses timestamps, severity levels, and messages
- Counts INFO, WARNING, and ERROR entries
- Detects malformed log lines
- Finds the most common ERROR message
- Reports the first and last valid timestamps
- Saves timestamped analysis reports automatically
- Includes a sample log file for testing

Requirements
------------

- Python 3

No external Python packages are required.

Project Structure
-----------------

    log-file-analyzer/
    ├── log_analyzer.py
    ├── README.md
    ├── .gitignore
    ├── sample-logs/
    │   └── server.log
    └── analysis-reports/
        └── example_report.txt

Usage
-----

Run the script from the project folder:

    python3 log_analyzer.py

When prompted, press Enter to analyze the default sample log:

    sample-logs/server.log

You can also enter a custom log file path.

Example Output
--------------

Log Analysis Report
===================

File Analyzed: sample-logs/server.log
Generated At: 2026-05-08 13:45:10

Summary
-------
Total Lines: 20
Valid Log Lines: 19
Malformed Lines: 1

Severity Counts
---------------
INFO: 9
WARNING: 4
ERROR: 6

Most Common Error
-----------------
Database connection failed: 3 times

Time Range
----------
First Timestamp: 2026-05-08 10:00:01
Last Timestamp: 2026-05-08 10:18:22

Malformed Lines
---------------
Line 16: BAD LOG LINE WITHOUT TIMESTAMP

Notes
-----

This project uses a simple log format:

    YYYY-MM-DD HH:MM:SS LEVEL Message

Supported severity levels:

    INFO
    WARNING
    ERROR

Lines that do not match the expected format are counted as malformed.

Future Improvements
-------------------

- Add command-line arguments instead of interactive input
- Export analysis results to JSON
- Support additional severity levels such as DEBUG and CRITICAL
- Add filtering by date range
- Add search by keyword
- Add unit tests for log parsing
Log File Analyzer
=================

A Python command-line tool that analyzes server-style log files and generates a summary report.

The tool reads a log file, validates each line, counts severity levels, identifies malformed lines, finds recurring ERROR and CRITICAL messages, supports keyword searching, and saves a timestamped analysis report.

Features
--------

- Reads server-style log files
- Parses timestamps, severity levels, and messages
- Supports DEBUG, INFO, WARNING, ERROR, and CRITICAL log levels
- Counts each severity level
- Detects malformed log lines
- Finds the most common ERROR message
- Finds the most common CRITICAL event
- Reports the first and last valid timestamps
- Supports keyword search
- Accepts a custom log file path from the command line
- Saves timestamped analysis reports automatically
- Includes a sample log file and example output report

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

The analyzer can accept up to two command-line arguments:

    python3 log_analyzer.py [log_file_path] [keyword]

In its base form, the analyzer uses the default sample log file:

    python3 log_analyzer.py

This analyzes:

    sample-logs/server.log

If the argument is an existing file, the analyzer treats it as the log file path:

    python3 log_analyzer.py sample-logs/server.log

If the argument is not an existing file, the analyzer treats it as a keyword and searches the default sample log:

    python3 log_analyzer.py database

If two arguments are given, the first argument is treated as the log file path and the second argument is treated as the keyword:

    python3 log_analyzer.py sample-logs/server.log database

In that case, the analyzer reads sample-logs/server.log and searches valid log entries for the keyword "database".

Notes
-----

This project uses a simple fixed log format so the parser can clearly validate each line.

Expected log format:

    YYYY-MM-DD HH:MM:SS LEVEL message text

Example valid log line:

    2026-05-08 13:05:12 ERROR Database connection failed

The keyword search checks valid parsed log entries. It searches across the timestamp, severity level, and message text.

Malformed lines are not included in keyword search results because they do not have a valid timestamp, severity level, and message structure.

Generated Reports
-----------------

Each run saves a timestamped report inside:

    analysis-reports/

Example generated filename:

    log_analysis_2026-05-08_130512.txt

The repository includes:

    analysis-reports/example_report.txt

Generated timestamp reports are ignored by .gitignore so the repository does not fill up with repeated output files.

Future Improvements
-------------------

- Add JSON export
- Add command-line flags such as --file and --keyword
- Add date range filtering
- Add severity-level filtering
- Add summary percentages for each severity level
- Add unit tests for log parsing
- Add support for additional log formats

import os
import sys
from datetime import datetime
from collections import Counter


DEFAULT_LOG_FILE = os.path.join("sample-logs", "server.log")

VALID_LEVELS = [
    "DEBUG",
    "INFO",
    "WARNING",
    "ERROR",
    "CRITICAL"
]


def read_log_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.readlines()

    except FileNotFoundError:
        return None

    except Exception as error:
        return f"Error reading file: {error}"


def parse_log_line(line):
    cleaned_line = line.strip()

    if cleaned_line == "":
        return None

    parts = cleaned_line.split(" ", 3)

    if len(parts) != 4:
        return None

    date_part = parts[0]
    time_part = parts[1]
    level = parts[2].upper()
    message = parts[3]

    timestamp_text = f"{date_part} {time_part}"

    try:
        datetime.strptime(timestamp_text, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None

    if level not in VALID_LEVELS:
        return None

    return {
        "timestamp": timestamp_text,
        "level": level,
        "message": message
    }


def create_severity_counts():
    severity_counts = {}

    for level in VALID_LEVELS:
        severity_counts[level] = 0

    return severity_counts


def line_contains_keyword(parsed_line, keyword):
    if keyword is None:
        return False

    keyword_lower = keyword.lower()

    timestamp_lower = parsed_line["timestamp"].lower()
    level_lower = parsed_line["level"].lower()
    message_lower = parsed_line["message"].lower()

    return (
        keyword_lower in timestamp_lower
        or keyword_lower in level_lower
        or keyword_lower in message_lower
    )


def analyze_logs(lines, keyword):
    total_lines = len(lines)
    valid_entries = []
    malformed_lines = []

    severity_counts = create_severity_counts()
    error_messages = Counter()
    critical_messages = Counter()
    keyword_matches = []

    for line_number, line in enumerate(lines, start=1):
        parsed_line = parse_log_line(line)

        if parsed_line is None:
            malformed_lines.append((line_number, line.strip()))
            continue

        valid_entries.append(parsed_line)

        level = parsed_line["level"]
        message = parsed_line["message"]

        severity_counts[level] += 1

        if level == "ERROR":
            error_messages[message] += 1

        if level == "CRITICAL":
            critical_messages[message] += 1

        if line_contains_keyword(parsed_line, keyword):
            keyword_matches.append((line_number, parsed_line))

    first_timestamp = "Unavailable"
    last_timestamp = "Unavailable"

    if len(valid_entries) > 0:
        first_timestamp = valid_entries[0]["timestamp"]
        last_timestamp = valid_entries[-1]["timestamp"]

    most_common_error = "No errors found"

    if len(error_messages) > 0:
        error_message, count = error_messages.most_common(1)[0]
        most_common_error = f"{error_message}: {count} times"

    most_common_critical = "No critical events found"

    if len(critical_messages) > 0:
        critical_message, count = critical_messages.most_common(1)[0]
        most_common_critical = f"{critical_message}: {count} times"

    return {
        "total_lines": total_lines,
        "valid_lines": len(valid_entries),
        "malformed_lines": malformed_lines,
        "severity_counts": severity_counts,
        "first_timestamp": first_timestamp,
        "last_timestamp": last_timestamp,
        "most_common_error": most_common_error,
        "most_common_critical": most_common_critical,
        "keyword": keyword,
        "keyword_matches": keyword_matches
    }


def build_keyword_match_line(line_number, parsed_line):
    return (
        f"Line {line_number}: "
        f"{parsed_line['timestamp']} "
        f"{parsed_line['level']} "
        f"{parsed_line['message']}"
    )


def build_report(file_path, analysis):
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines = [
        "Log Analysis Report",
        "===================",
        "",
        f"File Analyzed: {file_path}",
        f"Generated At: {generated_at}",
        "",
        "Summary",
        "-------",
        f"Total Lines: {analysis['total_lines']}",
        f"Valid Log Lines: {analysis['valid_lines']}",
        f"Malformed Lines: {len(analysis['malformed_lines'])}",
        "",
        "Severity Counts",
        "---------------",
    ]

    for level in VALID_LEVELS:
        lines.append(f"{level}: {analysis['severity_counts'][level]}")

    lines.extend([
        "",
        "Most Common Error",
        "-----------------",
        analysis["most_common_error"],
        "",
        "Most Common Critical Event",
        "--------------------------",
        analysis["most_common_critical"],
        "",
        "Time Range",
        "----------",
        f"First Timestamp: {analysis['first_timestamp']}",
        f"Last Timestamp: {analysis['last_timestamp']}",
    ])

    if analysis["keyword"] is not None:
        lines.extend([
            "",
            "Keyword Search",
            "--------------",
            f"Keyword: {analysis['keyword']}",
            f"Matches: {len(analysis['keyword_matches'])}",
        ])

        if len(analysis["keyword_matches"]) > 0:
            lines.append("")

            for line_number, parsed_line in analysis["keyword_matches"]:
                lines.append(build_keyword_match_line(line_number, parsed_line))

    if len(analysis["malformed_lines"]) > 0:
        lines.extend([
            "",
            "Malformed Lines",
            "---------------"
        ])

        for line_number, content in analysis["malformed_lines"]:
            lines.append(f"Line {line_number}: {content}")

    lines.append("")

    return "\n".join(lines)


def save_report(report):
    script_folder = os.path.dirname(os.path.abspath(__file__))
    reports_folder = os.path.join(script_folder, "analysis-reports")

    os.makedirs(reports_folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    filename = f"log_analysis_{timestamp}.txt"
    file_path = os.path.join(reports_folder, filename)

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(report)

    return file_path


def get_file_path_and_keyword():
    args = sys.argv[1:]

    if len(args) == 0:
        return DEFAULT_LOG_FILE, None

    if len(args) == 1:
        first_arg = args[0]

        if os.path.isfile(first_arg):
            return first_arg, None

        return DEFAULT_LOG_FILE, first_arg

    first_arg = args[0]
    second_arg = args[1]

    return first_arg, second_arg


def main():
    file_path, keyword = get_file_path_and_keyword()
    lines = read_log_file(file_path)

    if lines is None:
        print(f"Error: file not found: {file_path}")
        return

    if isinstance(lines, str):
        print(lines)
        return

    analysis = analyze_logs(lines, keyword)
    report = build_report(file_path, analysis)
    saved_path = save_report(report)

    print(report)
    print(f"Report saved to: {saved_path}")


if __name__ == "__main__":
    main()
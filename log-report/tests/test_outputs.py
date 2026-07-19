import json
from collections import Counter
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}


def _load_report():
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def _non_empty_log_lines():
    return [
        line.strip()
        for line in LOG_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def test_success_criterion_1_report_exists():
    """Success criterion 1: create /app/report.json."""
    assert REPORT_PATH.is_file(), "missing /app/report.json"


def test_success_criterion_2_valid_json_object():
    """Success criterion 2: report.json is valid JSON with an object at the top level."""
    assert isinstance(_load_report(), dict), "report.json must contain a JSON object"


def test_success_criterion_3_exact_schema_and_types():
    """Success criterion 3: use exactly the required keys and value types."""
    report = _load_report()
    assert set(report) == EXPECTED_KEYS, "report.json has missing or unexpected keys"
    assert type(report["total_requests"]) is int, "total_requests must be an integer"
    assert type(report["unique_ips"]) is int, "unique_ips must be an integer"
    assert type(report["top_path"]) is str, "top_path must be a string"


def test_success_criterion_4_total_requests():
    """Success criterion 4: total_requests equals the number of non-empty log lines."""
    assert _load_report()["total_requests"] == len(_non_empty_log_lines())


def test_success_criterion_5_unique_ips():
    """Success criterion 5: unique_ips equals the number of distinct first fields."""
    expected = len({line.split()[0] for line in _non_empty_log_lines()})
    assert _load_report()["unique_ips"] == expected


def test_success_criterion_6_top_path():
    """Success criterion 6: top_path is the most frequent request path."""
    paths = []
    for line in _non_empty_log_lines():
        quoted_request = line.split('"', maxsplit=2)[1]
        paths.append(quoted_request.split()[1])
    expected = Counter(paths).most_common(1)[0][0]
    assert _load_report()["top_path"] == expected

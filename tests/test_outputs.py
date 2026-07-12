import json
from pathlib import Path


REPORT = Path("/app/report.json")


def _load_report():
    with REPORT.open() as f:
        return json.load(f)


def test_report_is_valid_json_with_required_keys():
    """Success criterion 1: /app/report.json is valid JSON with the required keys."""
    assert REPORT.is_file(), "missing /app/report.json"
    data = _load_report()
    assert isinstance(data, dict)
    assert set(data.keys()) >= {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Success criterion 2: total_requests equals the number of non-empty log lines."""
    data = _load_report()
    assert data["total_requests"] == 6


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IPs."""
    data = _load_report()
    assert data["unique_ips"] == 3


def test_top_path():
    """Success criterion 4: top_path is the most frequently requested path."""
    data = _load_report()
    assert data["top_path"] == "/index.html"

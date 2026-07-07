import json
from pathlib import Path


def load_report():
    report = Path("/app/report.json")
    assert report.exists(), "report.json was not created"
    return json.loads(report.read_text())


def test_total_requests():
    """Success Criterion 1: report.json contains the correct total_requests value."""
    data = load_report()
    assert data["total_requests"] == 6


def test_unique_ips():
    """Success Criterion 2: report.json contains the correct unique_ips value."""
    data = load_report()
    assert data["unique_ips"] == 3


def test_top_path():
    """Success Criterion 3: report.json contains the correct top_path value."""
    data = load_report()
    assert data["top_path"] == "/index.html"
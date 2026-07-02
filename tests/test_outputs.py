import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _expected_stats():
  paths, ips, total = Counter(), set(), 0
  with LOG_PATH.open() as f:
    for line in f:
      line = line.strip()
      if not line:
        continue
      total += 1
      ips.add(line.split()[0])
      match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
      if match:
        paths[match.group(1)] += 1
  return {
    "total_requests": total,
    "unique_ips": len(ips),
    "top_path": paths.most_common(1)[0][0],
  }


def test_report_exists_and_is_valid_json():
  """Success criterion 1: /app/report.json exists and contains valid JSON with the three required fields."""
  assert REPORT_PATH.exists(), "report.json not found at /app/report.json"
  data = json.loads(REPORT_PATH.read_text())
  for field in ("total_requests", "unique_ips", "top_path"):
    assert field in data, f"missing required field: {field}"


def test_total_requests():
  """Success criterion 2: total_requests equals the number of requests in /app/access.log."""
  data = json.loads(REPORT_PATH.read_text())
  expected = _expected_stats()["total_requests"]
  assert data["total_requests"] == expected, (
    f"expected total_requests={expected}, got {data['total_requests']}"
  )


def test_unique_ips():
  """Success criterion 3: unique_ips equals the number of distinct client IP addresses in /app/access.log."""
  data = json.loads(REPORT_PATH.read_text())
  expected = _expected_stats()["unique_ips"]
  assert data["unique_ips"] == expected, (
    f"expected unique_ips={expected}, got {data['unique_ips']}"
  )


def test_top_path():
  """Success criterion 4: top_path equals the most frequently requested URL path in /app/access.log."""
  data = json.loads(REPORT_PATH.read_text())
  expected = _expected_stats()["top_path"]
  assert data["top_path"] == expected, (
    f"expected top_path={expected!r}, got {data['top_path']!r}"
  )

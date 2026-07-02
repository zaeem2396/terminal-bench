An Apache-style access log is at `/app/access.log`. Analyze the traffic and write a JSON summary report.

## Output

Save the report to `/app/report.json` with exactly these fields:

- `total_requests` — integer count of log lines (requests) in `access.log`
- `unique_ips` — integer count of distinct client IP addresses
- `top_path` — string path of the most frequently requested URL (e.g. `/index.html`)

## Success criteria

1. `/app/report.json` exists and contains valid JSON with the three required fields.
2. `total_requests` equals the number of requests in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in `/app/access.log`.
4. `top_path` equals the most frequently requested URL path in `/app/access.log`.

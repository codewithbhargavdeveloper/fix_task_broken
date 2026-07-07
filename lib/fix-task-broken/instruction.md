# Log Report Task

An Apache-style access log is available at `/app/access.log`.

Write a program that analyzes the log and generates a JSON file named `report.json` in `/app`.

Your output must satisfy all of the following success criteria:

1. `report.json` contains a field named `total_requests` whose value is the total number of log entries.
2. `report.json` contains a field named `unique_ips` whose value is the number of unique client IP addresses.
3. `report.json` contains a field named `top_path` whose value is the request path that appears most frequently in the log.

The JSON must be valid and include all three fields exactly as specified.
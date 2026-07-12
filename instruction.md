Parse the Apache-style access log at /app/access.log and write a JSON summary to /app/report.json.

Each non-empty line is one request. The client IP is the first whitespace-separated field. The request path is the path token inside the quoted request (for example, /index.html in "GET /index.html HTTP/1.1").

Success criteria:
1. Write a valid JSON object to /app/report.json that includes at least the keys total_requests, unique_ips, and top_path.
2. total_requests is an integer equal to the number of non-empty lines in /app/access.log.
3. unique_ips is an integer equal to the number of distinct client IP addresses in the log.
4. top_path is the string path that appears most often in the log (ties may be broken by choosing any most-frequent path; for this log there is a unique winner).

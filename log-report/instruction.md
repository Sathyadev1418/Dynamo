An Apache-style access log is available at `/app/access.log`. Parse that file and write the summary to `/app/report.json`.

## Success criteria

1. Create the file `/app/report.json`.
2. The file must contain valid JSON whose top-level value is an object.
3. The object must contain exactly the keys `total_requests`, `unique_ips`, and `top_path`. The values of `total_requests` and `unique_ips` must be integers, and the value of `top_path` must be a string.
4. `total_requests` must equal the number of non-empty lines in `/app/access.log`.
5. `unique_ips` must equal the number of distinct client IP addresses, where the client IP is the first whitespace-separated field of each non-empty line.
6. `top_path` must equal the request path that occurs most frequently, where the request path is the second whitespace-separated token inside each quoted HTTP request line.

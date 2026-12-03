"""Extract suspicious IP addresses from server log lines using comprehensions."""


def _parse_logs(logs: list[str]) -> list[tuple[str, str, str, int]]:
    """Parse log lines into IP, method, path and status records.

    Each line must contain exactly four whitespace-separated fields: the client
    IP, the HTTP method, the request path and the HTTP status code.

    Args:
        logs: Server log lines to parse.

    Returns:
        A list of ``(ip, method, path, status)`` tuples.

    Raises:
        TypeError: If the input or a log line has the wrong type.
        ValueError: If a line is malformed or the status is out of range.
    """
    if not isinstance(logs, list):
        raise TypeError("logs must be a list.")

    records: list[tuple[str, str, str, int]] = []
    for line in logs:
        if not isinstance(line, str):
            raise TypeError("Each log line must be a string.")

        parts = line.split()
        if len(parts) != 4:
            raise ValueError(f"Malformed log line: {line!r}")

        ip, method, path, status_text = parts
        if not ip.strip() or not method.strip() or not path.strip():
            raise ValueError(f"Malformed log line: {line!r}")

        try:
            status = int(status_text)
        except ValueError as exc:
            raise ValueError(f"Malformed HTTP status in log line: {line!r}") from exc

        if status < 100 or status > 599:
            raise ValueError(f"HTTP status out of range in log line: {line!r}")

        records.append((ip, method, path, status))

    return records


def extract_suspicious_ips(logs: list[str]) -> tuple[list[str], dict[str, int]]:
    """Return sorted suspicious IPs and the number of errors for each IP.

    A request is suspicious when its HTTP status is 500 or above.

    Args:
        logs: Server log lines to analyse.

    Returns:
        A sorted list of suspicious IP addresses and an IP-to-error-count map.

    Raises:
        TypeError: If the input or a log line has the wrong type.
        ValueError: If a line is malformed or the status is out of range.
    """
    records = _parse_logs(logs)

    suspicious_ips = {ip for ip, _method, _path, status in records if status >= 500}
    sorted_ips = sorted(suspicious_ips)
    counts = {
        ip: sum(
            1
            for record_ip, _method, _path, status in records
            if record_ip == ip and status >= 500
        )
        for ip in sorted_ips
    }

    return sorted_ips, counts


def main() -> None:
    """Run the sample logs and display suspicious IPs and error counts."""
    logs = [
        "10.0.0.1 GET /home 200",
        "10.0.0.2 POST /pay 500",
        "10.0.0.3 GET /cart 502",
        "10.0.0.2 GET /pay 503",
    ]

    ips, counts = extract_suspicious_ips(logs)
    print(f"ips = {ips}")
    print(f"counts = {counts}")


if __name__ == "__main__":
    main()

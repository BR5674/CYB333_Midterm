#!/usr/bin/env python3
"""
Basic TCP port scanner with argparse and range scanning.
Allowed targets: 127.0.0.1 and scanme.nmap.org
"""

import argparse
import socket
import time
from datetime import datetime


def scan_port(host: str, port: int, timeout: float) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        return result == 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple port scanner (Option 1)")
    parser.add_argument("host", help="Target host (127.0.0.1 or scanme.nmap.org)")
    parser.add_argument("start_port", type=int)
    parser.add_argument("end_port", type=int)
    parser.add_argument("--timeout", type=float, default=1.0)
    parser.add_argument("--delay", type=float, default=0.1)
    args = parser.parse_args()

    if args.start_port < 1 or args.end_port > 65535 or args.start_port > args.end_port:
        print("[ERROR] Invalid port range. Use 1–65535 and start <= end.")
        return

    try:
        ip = socket.gethostbyname(args.host)
    except socket.gaierror:
        print(f"[ERROR] Unable to resolve {args.host}")
        return

    print(f"[INFO] Scan started at {datetime.now().isoformat(timespec='seconds')}")
    print(f"[INFO] Scanning host: {args.host} ({ip})")
    print(f"[INFO] Port range: {args.start_port}-{args.end_port}")

    open_ports: list[int] = []

    for port in range(args.start_port, args.end_port + 1):
        if scan_port(ip, port, args.timeout):
            print(f"[OPEN]  Port {port}")
            open_ports.append(port)
        else:
            print(f"[CLOSED] Port {port}")
        time.sleep(args.delay)

    print("-" * 50)
    if open_ports:
        print("[RESULT] Open ports:", ", ".join(map(str, open_ports)))
    else:
        print("[RESULT] No open ports found.")
    print(f"[INFO] Scan finished at {datetime.now().isoformat(timespec='seconds')}")


if __name__ == "__main__":
    main()

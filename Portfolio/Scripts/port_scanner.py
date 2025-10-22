#!/usr/bin/env python3
"""Simple TCP port scanner (educational use only). Scans a range of ports and prints open ones."""

import socket
import sys
import argparse

def scan_host(host, start_port, end_port, timeout=0.5):
    open_ports = []
    for port in range(start_port, end_port + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        try:
            s.connect((host, port))
            open_ports.append(port)
        except Exception:
            pass
        finally:
            s.close()
    return open_ports

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Simple TCP port scanner')
    parser.add_argument('host', help='Target host (IP or domain)')
    parser.add_argument('--start', type=int, default=1, help='Start port')
    parser.add_argument('--end', type=int, default=1024, help='End port')
    args = parser.parse_args()

    results = scan_host(args.host, args.start, args.end)
    if results:
        print(f"Open ports on {args.host}: {', '.join(map(str, results))}")
    else:
        print(f"No open ports found on {args.host} in range {args.start}-{args.end}.")

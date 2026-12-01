#!/usr/bin/env python3
# tiny port scanner - 127.0.0.1 ONLY, on purpose.
# scanning machines you don't own or don't have permission for is not ok.
# usage: python3 portscan.py          (the common ports)
#        python3 portscan.py 1 1024   (a range, still localhost)
import socket
import sys

HOST = "127.0.0.1"  # hardcoded so the script can't be pointed at anyone else

COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445,
                3306, 3389, 5432, 5900, 6379, 8000, 8080, 27017]


def main():
    if len(sys.argv) == 3:
        ports = list(range(int(sys.argv[1]), int(sys.argv[2]) + 1))
    else:
        ports = COMMON_PORTS
    print(f"scanning {HOST}, {len(ports)} ports")
    for port in ports:
        s = socket.socket()
        s.settimeout(0.3)  # so a dropped connection doesn't hang the scan
        if s.connect_ex((HOST, port)) == 0:
            try:
                service = socket.getservbyport(port)
            except OSError:
                service = "?"
            print(f"  open: {port} ({service})")
        s.close()
    print("done")


if __name__ == "__main__":
    main()

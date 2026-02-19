#!/usr/bin/env python3

import socket
import threading
from queue import Queue

# =========================
# Configuration
# =========================
TARGET = "127.0.0.1"      # Change to target IP
START_PORT = 1
END_PORT = 1024
THREADS = 100

queue = Queue()
open_ports = []


# =========================
# Port Scan Function
# =========================
def scan_port(port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            result = s.connect_ex((TARGET, port))
            if result == 0:
                print(f"[+] Port {port} is OPEN")
                open_ports.append(port)
    except:
        pass


# =========================
# Worker Thread
# =========================
def worker():
    while not queue.empty():
        port = queue.get()
        scan_port(port)
        queue.task_done()


# =========================
# Main Function
# =========================
def main():
    print(f"\n[+] Scanning Target: {TARGET}")
    print(f"[+] Port Range: {START_PORT}-{END_PORT}\n")

    # Add ports to queue
    for port in range(START_PORT, END_PORT + 1):
        queue.put(port)

    # Create threads
    threads = []
    for _ in range(THREADS):
        t = threading.Thread(target=worker)
        t.start()
        threads.append(t)

    # Wait for completion
    for t in threads:
        t.join()

    print("\n[+] Scan Completed!")
    print(f"[+] Open Ports: {open_ports}")


if __name__ == "__main__":
    main()

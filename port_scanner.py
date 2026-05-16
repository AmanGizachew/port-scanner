import socket
import threading
from queue import Queue
import sys
import argparse
from datetime import datetime
import os

# ====================== CONFIG ======================
port_queue = Queue()
open_ports = []
lock = threading.Lock()

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1.0)
        result = sock.connect_ex((target, port))
        sock.close()
        
        if result == 0:
            with lock:
                open_ports.append(port)
                print(f"[+] Port {port:<5} OPEN")
    except:
        pass

def worker(target):
    while True:
        port = port_queue.get()
        scan_port(target, port)
        port_queue.task_done()

def port_scanner(target, start_port=1, end_port=1024, threads=150):
    print(f"\n{'='*65}")
    print(f"🔍 PORT SCANNER")
    print(f"Target     : {target}")
    print(f"Range      : {start_port} - {end_port}")
    print(f"Threads    : {threads}")
    print(f"Started at : {datetime.now()}")
    print(f"{'='*65}\n")

    # Fill queue
    for p in range(start_port, end_port + 1):
        port_queue.put(p)

    # Start threads
    for _ in range(threads):
        t = threading.Thread(target=worker, args=(target,), daemon=True)
        t.start()

    port_queue.join()

    # Results
    print(f"\n{'='*65}")
    print(f"✅ Scan Finished at {datetime.now()}")
    
    if open_ports:
        open_ports.sort()
        print(f"\n🎯 Found {len(open_ports)} Open Ports:\n")
        for port in open_ports:
            try:
                service = socket.getservbyport(port)
                print(f"   {port:<6} → {service}")
            except:
                print(f"   {port}")
    else:
        print("No open ports found in the given range.")

    # Save results automatically
    with open("scan_results.txt", "w") as f:
        f.write(f"Port Scan Report - {datetime.now()}\n")
        f.write(f"Target: {target}\n")
        f.write(f"Ports: {start_port}-{end_port}\n\n")
        if open_ports:
            for port in open_ports:
                f.write(f"Port {port} OPEN\n")
        else:
            f.write("No open ports found.\n")
    print(f"\n💾 Results saved to: scan_results.txt")
    print(f"{'='*65}")

if __name__ == "__main__":
    if len(sys.argv) == 1:
        target = input("Enter target (IP or hostname): ").strip()
        if target:
            try:
                ip = socket.gethostbyname(target)
                port_scanner(ip, 1, 1000, 150)
            except:
                print("❌ Cannot resolve target.")
    else:
        parser = argparse.ArgumentParser(description="Socket Port Scanner by Aman")
        parser.add_argument("target", help="Target IP or Hostname")
        parser.add_argument("-s", "--start", type=int, default=1, help="Start port")
        parser.add_argument("-e", "--end", type=int, default=1024, help="End port")
        parser.add_argument("-t", "--threads", type=int, default=150, help="Number of threads")
        args = parser.parse_args()

        try:
            target_ip = socket.gethostbyname(args.target)
            print(f"🌐 Resolved {args.target} → {target_ip}")
            port_scanner(target_ip, args.start, args.end, args.threads)
        except Exception as e:
            print(f"❌ Error: {e}")

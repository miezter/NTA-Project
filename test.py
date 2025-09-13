from scapy.all import sniff, get_if_list, IP, TCP, UDP
from collections import defaultdict
import time
import csv
import os

print("Available interfaces:", get_if_list())

# Setup CSV file
csv_filename = "traffic_log.csv"
if not os.path.isfile(csv_filename):
    with open(csv_filename, mode='w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Time", "Source IP", "Destination IP", "Protocol", "Packet Size"])

# Summary statistics
packet_count = 0
byte_count = 0
protocol_stats = defaultdict(int)
ip_traffic = defaultdict(int)

def packet_callback(packet):
    global packet_count, byte_count

    if IP in packet:
        ip_src = packet[IP].src
        ip_dst = packet[IP].dst
        proto = "TCP" if TCP in packet else "UDP" if UDP in packet else "Other"
        size = len(packet)
        timestamp = time.strftime("%d-%m-%Y %H:%M:%S")

        # Display packet info
        print(f"[+] {ip_src} --> {ip_dst} | Protocol: {proto} | Size: {size} bytes")

        # Update stats
        packet_count += 1
        byte_count += size
        protocol_stats[proto] += 1
        ip_traffic[(ip_src, ip_dst)] += 1

        # Write to CSV
        with open(csv_filename, mode='a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([timestamp, ip_src, ip_dst, proto, size])

        # Optional: Show summary every 20 packets
        if packet_count % 20 == 0:
            print("\n====== Live Summary ======")
            print(f"Total Packets: {packet_count}")
            print(f"Total Data: {byte_count / 1024:.2f} KB")
            print("Protocol Counts:")
            for proto, count in protocol_stats.items():
                print(f"  {proto}: {count}")
            print("Top 5 IP Pairs:")
            for (src, dst), count in sorted(ip_traffic.items(), key=lambda x: -x[1])[:5]:
                print(f"  {src} -> {dst}: {count} packets")
            print("==========================\n")

print("Starting packet sniffing... Press Ctrl+C to stop.")
sniff(filter="ip", iface="Wi-Fi", prn=packet_callback, store=False)



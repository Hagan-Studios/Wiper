import scapy.all as scapy
import socket
import tkinter as tk

def scan(ip_range):
    arp_request = scapy.ARP(pdst=ip_range)
    broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request_broadcast = broadcast / arp_request
    # timeout=2 allows more time for slower devices to respond
    answered_list = scapy.srp(arp_request_broadcast, timeout=2, verbose=False)[0]

    devices = []
    for element in answered_list:
        ip = element[1].psrc
        mac = element[1].hwsrc
        # Try to resolve the hostname
        try:
            # socket.gethostbyaddr returns (hostname, alias_list, ip_address_list)
            hostname = socket.gethostbyaddr(ip)[0]
        except (socket.herror, socket.gaierror):
            hostname = "Unknown"
        devices.append({"ip": ip, "mac": mac, "name": hostname})
    return devices

def display_results(results_list):
    print(f"{'IP Address':<16} {'MAC Address':<20} {'Device Name'}")
    print("-" * 60)
    for device in results_list:
        print(f"{device['ip']:<16} {device['mac']:<20} {device['name']}")

def exce():
    target_range = inp.get()
    scan_results = scan(target_range)
    for i in range(len(scan_results)):
        lb = tk.Label(root,text=scan_results[i]["ip"])
        lb.grid(row=i+4,column=1)
        lbm = tk.Label(root,text=scan_results[i]["mac"])
        lbm.grid(row=i+4,column=3)
        lbn = tk.Label(root,text=scan_results[i]["name"])
        lbn.grid(row=i+4,column=5)

# Use your actual local network range (e.g., 192.168.1.1/24)
target_range = "192.168.0.1/24"
scan_results = scan(target_range)
display_results(scan_results)

root = tk.Tk()
root.title("Wifi Mapper")
root.geometry("600x600")
root.resizable(False,False)

title = tk.Label(root,text="Wifi Mapper",font=("monospace",20))
title.grid(row=0,column=3)

l1 = tk.Label(root,text="Enter IP",font=("monospace",15))
l1.grid(row=1,column=3)

inp = tk.Entry(root,font=("monospace",20))
inp.grid(row=2,column=3)

btn = tk.Button(root,text="Enter",command=exce)
btn.grid(row=3,column=3)

root.mainloop()

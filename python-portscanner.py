import nmap

nm = nmap.PortScanner()

target = "10.50.133.228" 
options = "-sV -sC -oN scan_results"

nm.scan(target, arguments=options)

for host in nm.all_hosts():
    print("Host: %s (%s)" % (host, nm[host].hostname()))
    print("State: %s" % nm[host].state())

    for protocol in nm[host].all_protocols():
        print("Protocol:", protocol)

        port_info = nm[host][protocol]

        for port in sorted(port_info.keys()):
            info = port_info[port]
            state = info.get("state", "unknown")
            service = info.get("name", "unknown")

            print("Port: %s\tState: %s\tService: %s" % (port, state, service))

    print("-" * 50)
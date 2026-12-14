# Practical 1: Network Scanning and Service Enumeration with Nmap

## Aim

Scan a local machine to identify network services, open ports, service versions, OS details, and web information using Nmap and its Scripting Engine (NSE).

## Environment

- OS: CachyOS / Arch Linux
- Target: local machine (`127.0.0.1`)
- Tools: Nmap, `ip`, `ss`, Python 3 HTTP server

## Procedure

1. Check Nmap is installed: `nmap --version`.
2. Inspect interfaces and routes with `ip -br addr` and `ip route`.
3. List listening TCP/UDP services: `sudo ss -tulnp`.
4. Run a basic local scan: `nmap 127.0.0.1`.
5. Detect service versions on a chosen port: `nmap -sV -p 3000 127.0.0.1`; inspect its owner with `sudo ss -ltnp 'sport = :3000'`.
6. Create a test page and serve it locally:

   ```sh
   mkdir -p ~/nmap-practical && cd ~/nmap-practical
   printf '<title>Nmap Practical Lab</title><h1>Network Scanning</h1>\n' > index.html
   python3 -m http.server 8000 --bind 127.0.0.1
   ```

7. In another terminal, scan the test service: `nmap -sV -p 8000 127.0.0.1`.
8. Run NSE checks: `nmap -p 8000 --script http-title,http-headers,http-methods 127.0.0.1`.
9. Attempt OS detection on selected ports: `sudo nmap -O -p 3000,8000 127.0.0.1`.
10. Save outputs for later review:

   ```sh
   mkdir -p ~/nmap-practical/results && cd ~/nmap-practical/results
   nmap 127.0.0.1 -oN port-scan.txt
   nmap -sV -p 3000,8000 127.0.0.1 -oN service-detection.txt
   sudo nmap -O -p 3000,8000 127.0.0.1 -oN os-detection.txt
   nmap -p 8000 --script http-title,http-headers,http-methods 127.0.0.1 -oN nse-results.txt
   ```

## Result

The scans enumerate local ports and services, demonstrate service-version and OS detection, and collect HTTP title, header, and method information from the test server. Results vary with the services running on the machine.

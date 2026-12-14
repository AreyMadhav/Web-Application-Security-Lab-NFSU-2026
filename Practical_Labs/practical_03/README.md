# Practical 3: Web Server Fingerprinting and Technology Detection

## Aim

Identify web technologies, server software, HTTP headers, services, and versions using common reconnaissance tools.

## Tools

WhatWeb, Nmap, cURL, Nikto, and HTTPie. On Arch Linux, the source lists `sudo pacman -S nmap curl wget nikto httpie` and `yay -S whatweb`; check tool versions with their respective `--version` options.

## Procedure

Use the reserved `example.com` domain for demonstration, or another explicitly authorized target.

1. Inspect response headers: `curl -I https://example.com`.
2. Fingerprint technologies: `whatweb https://example.com` and, for detail, `whatweb -v https://example.com`.
3. Probe HTTP/HTTPS services: `nmap -sV -p 80,443 example.com`.
4. Check common web server issues: `nikto -h https://example.com`. This makes active requests and can generate traffic.
5. Inspect headers using HTTPie: `http HEAD https://example.com`.
6. Review headers in compact form: `curl -sI https://example.com`.

## Result

Fingerprinting can indicate server software, frameworks, headers, and exposed services. Proxies and CDNs may obscure origin details, and tool results are estimates that should be interpreted in context. Only scan targets within your authorization.

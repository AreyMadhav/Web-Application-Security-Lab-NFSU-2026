# Practical 06: Juice Shop scan target

Requires Docker Engine and Compose. Run `docker compose up -d`, confirm `curl -I http://127.0.0.1:3006`, then run `nikto -h http://127.0.0.1:3006` or configure ZAP to scan that URL. Review alerts manually. Stop with `docker compose down`.

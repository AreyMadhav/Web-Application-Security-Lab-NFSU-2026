# Web Application Security Laboratory Practicals

**A friendly learning guide to the practicals Web Application Security**  
**By AreyMadhav**

📄 [View or download the practical list (WAS-26-27-PR.pdf)](./WAS-26-27-PR.pdf)

Welcome! This repository accompanies the *MSCS26-PC-102L: Web Application Security Laboratory* practical list. It brings together small, hands-on exercises for understanding common web and API security problems, how to recognize them, and how safer implementations reduce risk.

> **Learn safely:** Run these intentionally vulnerable examples only on your own computer or in an isolated lab you are authorized to use. Do not test public websites, networks, accounts, or cloud resources without explicit permission. Use synthetic data and stop local services when you finish.

## What is in this workspace?

The syllabus names 30 practicals. This workspace contains folders for practicals 1–30. Practicals 1–4 and 8 currently have Markdown writeups based on `main.tex`; some later exercises are implemented as small local Flask/PHP demos and some are supplied as Docker-based labs. A folder is a learning guide or fixture, not necessarily a complete implementation of every technique in the syllabus.

| No. | Practical topic | Workspace guide |
|---:|---|---|
| 1 | Nmap scanning and service enumeration | [practical_01](Practical_Labs/practical_01/README.md) — Markdown writeup |
| 2 | Passive information gathering and OSINT | [practical_02](Practical_Labs/practical_02/README.md) — Markdown writeup |
| 3 | Web server fingerprinting and technology detection | [practical_03](Practical_Labs/practical_03/README.md) — Markdown writeup |
| 4 | Email security and SPF/DKIM/DMARC analysis | [practical_04](Practical_Labs/practical_04/README.md) — Markdown writeup |
| 5 | Proxy and HTTP traffic interception | [practical_05](Practical_Labs/practical_05/) — local request-tampering target for use with Burp Suite or ZAP |
| 6 | Automated vulnerability scanning | [practical_06](Practical_Labs/practical_06/) — Juice Shop container scan target |
| 7 | WAF detection and bypass concepts | [practical_07](Practical_Labs/practical_07/) — local ModSecurity CRS and Juice Shop comparison |
| 8 | HTTP method detection and exploitation | [practical_08](Practical_Labs/practical_08/README.md) — Markdown writeup |
| 9 | Secure source code review (SAST concepts) | [practical_09](Practical_Labs/practical_09/) — simple code-pattern checks |
| 10 | Clickjacking | [practical_10](Practical_Labs/practical_10/) — vulnerable and header-protected response examples |
| 11 | Password attacks | [practical_11](Practical_Labs/practical_11/) — local login fixture for discussing weak authentication |
| 12 | Cross-site scripting (XSS) | [practical_12](Practical_Labs/practical_12/) — reflected input and escaped response comparison |
| 13 | SQL injection | [practical_13](Practical_Labs/practical_13/) — in-memory SQLite login and profile fixture |
| 14 | Host header injection | [practical_14](Practical_Labs/practical_14/) — password-reset link demo |
| 15 | CSRF and SSRF | [practical_15](Practical_Labs/practical_15/) — local CSRF token comparison and fixed SSRF fixture |
| 16 | Command and code injection | [practical_16](Practical_Labs/practical_16/) — local input-validation demonstration |
| 17 | Local/remote file inclusion | [practical_17](Practical_Labs/practical_17/) — isolated PHP container |
| 18 | File upload security | [practical_18](Practical_Labs/practical_18/) — isolated PHP upload container with a harmless proof file |
| 19 | Server-side template injection (SSTI) | [practical_19](Practical_Labs/practical_19/) — Jinja rendering comparison |
| 20 | JWT token attacks | See the original [JWT-SecLabs GitHub repository](https://github.com/HiitCat/JWT-SecLabs) for the full set of JWT exercises and instructions. |
| 21 | Vulnerable-machine testing workflow | [practical_21](Practical_Labs/practical_21/) — prerequisite helper; requires an instructor-approved isolated VM |
| 22 | Leaky API lab setup | See the original [OWASP crAPI GitHub repository](https://github.com/OWASP/crAPI) and its setup guide. A local launcher/check is in [practical_22](./practical_22/). |
| 23 | API endpoint discovery and fuzzing | [practical_23](Practical_Labs/practical_23/) — local endpoint fixture |
| 24 | Broken object-level authorization (BOLA/IDOR) | [practical_24](Practical_Labs/practical_24/) — local order ownership fixture |
| 25 | Broken user authentication | [practical_25](Practical_Labs/practical_25/) — local API login fixture |
| 26 | Excessive data exposure and mass assignment | [practical_26](Practical_Labs/practical_26/) — profile response and protected-field comparison |
| 27 | Broken function-level authorization | [practical_27](Practical_Labs/practical_27/) — local role-based access challenge |
| 28 | Security misconfiguration and API inventory | [practical_28](Practical_Labs/practical_28/) — old and current API version fixture |
| 29 | GraphQL security testing | [practical_29](Practical_Labs/practical_29/) — local GraphQL training fixture |
| 30 | Cloud storage misconfiguration | [practical_30](Practical_Labs/practical_30/) — local storage emulator exercises and synthetic objects |

## Getting started

1. Read the README inside the practical folder you want to study. It contains that exercise's specific setup and stop instructions.
2. Keep Docker-based targets and local web apps bound to your own machine wherever possible. Check the folder instructions before starting containers.
3. Use the provided `lab.py` or other helper only as described by that practical. Some scripts are small prerequisite checks; they do not automatically perform a full syllabus exercise.
4. Observe the request, response, or configuration, then compare the vulnerable behavior with the safer example where one is provided.
5. Stop the app or container using its README instructions when you are done.

Most local Python web examples use Flask. Docker exercises require Docker Engine and Docker Compose. Dependencies and setup can vary between practicals, so follow each folder's README rather than assuming a single command works for every lab.

## A useful way to study

For each exercise, write down: **what input or setting is being checked, what behavior you observed, what security impact it could have, and what control would prevent it**. Focus on understanding the cause and mitigation, not just reproducing a result. Use test accounts and fictional data only.

## Reference

The practical numbering and titles are based on [`WAS-26-27-PR.pdf`](./WAS-26-27-PR.pdf). Some source projects are maintained upstream; see the linked crAPI and JWT-SecLabs repositories for their original documentation and licenses.

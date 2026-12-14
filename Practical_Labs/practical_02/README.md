# Practical 2: Passive Information Gathering and OSINT

## Aim

Explore public information gathering using Google search operators, Shodan, Censys, OSINT Framework, and GitHub secret scanning concepts.

## Procedure

### Google Dorking

Use advanced operators on authorized or intentionally public targets. Examples:

```text
site:example.com
site:example.com filetype:pdf
site:example.com intitle:"index of"
site:example.com inurl:login
```

Observe indexed results and record the types of information exposed. Do not access restricted material.

### Shodan

Sign in at [Shodan](https://www.shodan.io), search a general service category such as `port:443`, and note publicly displayed ports, service banners, and device information.

### Censys

Use [Censys](https://platform.censys.io/home) to explore host and certificate search. Search only domains or assets you own or are authorized to assess; record exposed services, certificates, and host details.

### OSINT Framework

Browse [OSINT Framework](https://osintframework.com) categories such as username, email, domain, and social network research. Note tools and the public information each can locate.

### GitHub exposure review

Review only authorized test repositories and synthetic data. Learn how credentials can remain exposed in files or commit history, and review GitHub secret scanning features. Never use discovered credentials; report real secrets responsibly and arrange immediate revocation.

## Result

The practical demonstrates how public search and asset-discovery services can reveal an organization's digital footprint and how exposed secrets create risk. Conduct searches within authorized scope and document observations without attempting access.

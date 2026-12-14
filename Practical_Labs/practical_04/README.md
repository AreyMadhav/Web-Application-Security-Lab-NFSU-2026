# Practical 4: Email Security and Authentication

## Aim

Analyze email authentication and phishing indicators by examining message headers and DNS records for SPF, DKIM, and DMARC.

## Concepts

- **SPF** identifies mail servers authorized by a domain.
- **DKIM** lets recipients verify a domain's cryptographic signature and message integrity.
- **DMARC** applies domain alignment checks and publishes handling/reporting policy.

Common phishing indicators include a mismatched `From` and `Reply-To`, suspicious links or attachments, urgent language, and failed authentication results.

## Procedure

The source practical uses `areymadhav.com`; substitute a domain you own or are authorized to assess.

1. Find mail exchangers: `dig MX areymadhav.com` (or `dig MX areymadhav.com +short`).
2. Find TXT records and identify any SPF record: `dig TXT areymadhav.com +short`; look for `v=spf1`.
3. Check DMARC: `dig TXT _dmarc.areymadhav.com +short`. No answer may mean no DMARC record is published.
4. For DKIM, inspect a message you control, find the `d=` domain and `s=` selector in `DKIM-Signature`, then query `<selector>._domainkey.<domain>`; for example: `dig TXT google._domainkey.areymadhav.com +short`. Replace `google` with the actual selector. DNS presence alone does not verify a particular message's signature.
5. In your mail client, open a message's original/source view and examine `From`, `Reply-To`, `Return-Path`, `Received`, `Authentication-Results`, and `DKIM-Signature`.
6. Assess the simulated message: `From: hello@areymadhav.com`, `Reply-To: attacker@example.net`, urgent account warning, and a link to `example.net`. Note the address mismatch, urgency, and external URL.

## Result

DNS lookups reveal published email policy and mail infrastructure; message headers provide authentication and routing evidence. Treat suspicious credentials or messages safely and report genuine exposed secrets through responsible channels.

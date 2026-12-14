# Practical 05: request tampering target

Run `python3 lab.py` in one terminal. Configure Burp or ZAP to proxy to the local app at `http://127.0.0.1:5005`, submit a POST to `/login`, then change `role=user` to `role=admin` and forward it. Stop the app with Ctrl-C.

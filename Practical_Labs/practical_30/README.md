# Practical 30: local storage emulators

The Azurite source checkout is at `{dont/think/much/run/azurite}`. Run `docker compose up --build -d` from this directory, install the client with `python3 -m pip install -r requirements.txt`, and run `python3 azurite_lab.py`. The script creates synthetic public and private containers, uploads a harmless object, and compares anonymous access. Azurite Blob binds to `127.0.0.1:10000`. Stop with `docker compose down`.

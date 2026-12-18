![Scorpion-X](banner.svg)

# SCORPION-X · The Web Recon Predator

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://python.org) ![Module](https://img.shields.io/badge/OSINT-Web%20Recon-b6ff39) ![Kali](https://img.shields.io/badge/Platform-Kali%20Linux-151515) ![Status](https://img.shields.io/badge/Status-Source%20Included-brightgreen)

> A lightweight, same-origin web reconnaissance utility that enumerates visited URLs and extracts publicly visible email addresses and phone numbers from an authorized website.

## Hacker-themed front interface
Open [`index.html`](index.html) in your browser. It is a **static demonstration interface**, not a live scanner or API server.

## Features
- Same-origin BFS crawl of HTML links and linked resources.
- Configurable page limit and timeout.
- Email recognition using regular expressions and `mailto:` extraction.
- Indian mobile-number detection plus `tel:` link extraction.
- URL normalization, fragment stripping and visited-page tracking.
- Terminal results listing visited count and distinct contacts.

## Install (Kali / Debian / Ubuntu)
```bash
sudo apt update
sudo apt install -y python3 python3-venv
git clone https://github.com/2002ABHISHEK/scorpion-x.git
cd scorpion-x
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
If using the downloaded ZIP, extract it and run these commands from the `scorpion-x` directory without cloning.

## Run
```bash
python3 scorpion.py --help
python3 scorpion.py https://your-authorized-domain.example --limit 50 --timeout 8
python3 scorpion.py https://your-authorized-domain.example -l 15 -t 10
```
If the URL is omitted, the CLI prompts for one. `--limit` defaults to **50** pages and `--timeout` to **8** seconds.

## Output
Reports the count of visited URLs, unique email addresses and phone numbers, followed by the observed values. Current source **does not export JSON**; that is a future enhancement.

## Current scope and limitations
This uploaded implementation is a crawler/contact extractor. It **does not currently implement a 50–500 endpoint guarantee**, subdomain discovery, service scanning, or a graphical live scanner. A page limit controls maximum visits, not a guarantee of endpoint discovery. It follows same-origin URLs but request redirects should be reviewed before scanning untrusted web applications. Phone patterns are partly tuned to India and may miss other formats.

## Attribution
The supplied source has an existing `Made by : SANTOSHI` banner. This attribution has been retained in the uploaded code; confirm provenance and appropriate sharing rights before publishing it as your own work.

## Research safety
Run only on assets you own or are authorized to assess. Avoid gathering private contact information unnecessarily and respect site terms, privacy, and rate limits.

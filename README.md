<p align="center"><img src="banner.svg" alt="SCORPION-X | Evidence Ledger" width="100%"></p>

# SCORPION-X | Evidence Ledger

> Offline HTML inventory and JSON evidence export

![Python](https://img.shields.io/badge/Python-3.9%2B-2ea44f?logo=python)
![Linux](https://img.shields.io/badge/Linux-Kali%20%7C%20Parrot%20%7C%20Ubuntu-111111?logo=linux)
![License](https://img.shields.io/badge/License-MIT-brightgreen)

## Linux quick start

```bash
git clone https://github.com/2002ABHISHEK/scorpion-x.git
cd scorpion-x
bash run.sh /path/to/saved-page.html --json-output scorpion-report.json
```
The new `scorpion_report.py` processes a locally saved HTML document, deduplicates referenced links and explicit mailto/tel links, and writes structured JSON. It never fetches a website. The original uploaded `scorpion.py` remains available separately in the repository history; this entrypoint does not run it. The original source credits SANTOSHI; attribution and redistribution rights must be respected.

## Linux terminal interface

The following are original Linux terminal screenshots supplied by the project author.

**Original Scorpion terminal banner**

![Original Scorpion terminal banner](scorpion-terminal.webp)


## Frontend preview

Open `index.html` from the cloned directory. The HTML/CSS terminal preview is a static demonstration, not a live browser scanner.

## License and responsible use

MIT — see [LICENSE](LICENSE) for license text. Third-party code is subject to its original terms. Use security tools only in authorized lab environments or within a documented testing scope.

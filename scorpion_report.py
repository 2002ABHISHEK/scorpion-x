#!/usr/bin/env python3
"""Scorpion-X offline inventory exporter for locally saved HTML.

Evidence Ledger maintainer: Abhishek Jyant.
Historical Scorpion attribution is preserved in ATTRIBUTION.md.
"""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import sys

BANNER = r"""
============================================================
  S C O R P I O N - X   /   E V I D E N C E  L E D G E R
  Local HTML evidence  |  Structured JSON export
  Made by: ABHISHEK JYANT (Evidence Ledger edition)
============================================================
"""
class Inventory(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=set(); self.mailto=set(); self.tel=set()
    def handle_starttag(self, tag, attrs):
        for key,value in attrs:
            if key not in ("href","src") or not value: continue
            if value.startswith("mailto:"): self.mailto.add(value.split(":",1)[1].split("?",1)[0])
            elif value.startswith("tel:"): self.tel.add(value.split(":",1)[1])
            elif not value.startswith(("javascript:","data:")): self.links.add(value)

def main():
    p = argparse.ArgumentParser(
        description="Create a JSON inventory of a saved HTML document",
        epilog="Evidence Ledger edition — Made by: ABHISHEK JYANT",
    )
    p.add_argument("html_file", nargs="?", type=Path, help="Local HTML file")
    p.add_argument("--json-output", "-o", type=Path,
                   help="Destination JSON file (default: scorpion-report.json)")
    a = p.parse_args()
    print(BANNER)
    try:
        if a.html_file is None:
            if not sys.stdin.isatty():
                p.print_help()
                return
            selected = input("Local HTML file (blank to exit): ").strip()
            if not selected:
                return
            a.html_file = Path(selected).expanduser()
            if a.json_output is None:
                selected = input("JSON output [scorpion-report.json]: ").strip()
                if selected:
                    a.json_output = Path(selected).expanduser()
        a.json_output = (a.json_output or Path("scorpion-report.json")).expanduser()
        a.html_file = a.html_file.expanduser()
        if a.html_file.resolve() == a.json_output.resolve():
            p.error("Input and JSON output must be different files.")
        if not a.html_file.is_file():
            p.error("Input must be an existing local HTML file.")
        parser = Inventory()
        parser.feed(a.html_file.read_text(encoding="utf-8"))
        parser.close()
        report = {
            "source": a.html_file.name,
            "mode": "offline",
            "links": sorted(parser.links),
            "declared_email_links": sorted(parser.mailto),
            "declared_phone_links": sorted(parser.tel),
        }
        a.json_output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                                 encoding="utf-8")
        print(f"[+] JSON report written: {a.json_output.resolve()}")
    except (OSError, ValueError) as exc:
        p.error(str(exc))
    except (EOFError, KeyboardInterrupt):
        print("\n[!] Cancelled.")
        return


if __name__ == "__main__":
    main()

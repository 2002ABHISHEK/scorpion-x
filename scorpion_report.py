#!/usr/bin/env python3
"""Scorpion-X offline inventory exporter for locally saved HTML."""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urlsplit

BANNER = r"""
============================================================
  S C O R P I O N - X   /   E V I D E N C E  L E D G E R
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
    p=argparse.ArgumentParser(description="Create a JSON inventory of a saved HTML document")
    p.add_argument("html_file",nargs="?",type=Path)
    p.add_argument("--json-output","-o",type=Path,default=Path("scorpion-report.json"))
    a=p.parse_args(); print(BANNER)
    if a.html_file is None: p.print_help(); return
    try:
        parser=Inventory(); parser.feed(a.html_file.read_text(encoding="utf-8"))
        report={"source":a.html_file.name,"mode":"offline","links":sorted(parser.links),
                "declared_email_links":sorted(parser.mailto),"declared_phone_links":sorted(parser.tel)}
        a.json_output.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
        print(f"[+] JSON report written: {a.json_output}")
    except (OSError, ValueError) as exc:p.error(str(exc))
if __name__ == "__main__":main()

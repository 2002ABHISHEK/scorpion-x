<div align="center">

<img src="banner.svg" alt="SCORPION-X — Evidence Ledger" width="100%">

# SCORPION-X — Evidence Ledger

**Local HTML inventory · Structured JSON evidence**

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Linux](https://img.shields.io/badge/Platform-Linux-101510?style=for-the-badge&logo=linux&logoColor=9AFF2D)](https://www.kernel.org/)
[![License](https://img.shields.io/badge/License-MIT-00B85A?style=for-the-badge)](LICENSE)
[![Interface](https://img.shields.io/badge/Interface-CLI-0D2015?style=for-the-badge&logo=gnometerminal&logoColor=9AFF2D)](#terminal-interface)

**Maintained by [Abhishek Jyant](https://github.com/2002ABHISHEK)**

[Overview](#overview) · [Capabilities](#capabilities) · [Architecture](#architecture) · [Quick start](#quick-start) · [Command reference](#command-reference) · [Examples](#worked-example) · [License](#license)

</div>

---

## Overview

Scorpion-X Evidence Ledger is the local evidence-review edition of the Scorpion project. It turns the link references and declared contact channels in a **previously saved HTML document** into a structured, repeatable JSON inventory. The output is intended for documentation, classroom demonstrations and review of authorized exported evidence.

**Design goals:** predictable output, minimal dependencies, deduplication, local processing and a clear distinction between observed references and verified findings.

| Project attribute | Detail |
|---|---|
| Primary language | Python |
| Active entry point | `scorpion_report.py` |
| Interface | Interactive terminal help and command-line arguments |
| Input | UTF-8 HTML file already on disk |
| Output | Indented JSON evidence inventory |
| Network activity | None in the Evidence Ledger exporter |
| Historical implementation | Original `scorpion.py`, retained for provenance |

## Capabilities

| Capability | Description |
|---|---|
| HTML reference inventory | Collects `href` and `src` attribute values with a standard-library HTML parser. |
| Declared email links | Records explicit `mailto:` links; removes the mail link's query portion. |
| Declared phone links | Records explicit `tel:` values. |
| Deduplication | Sets eliminate repeated literal values; sorted output makes comparisons easier. |
| Structured JSON | Writes named arrays and source metadata to a specified output file. |
| Local execution | Processes saved documents without fetching a site, visiting links or making HTTP requests. |

## Architecture

```mermaid
flowchart LR
  A[Saved HTML file] --> B[HTMLParser]
  B --> C[Attribute classification]
  C --> D[Deduplicate and sort]
  D --> E[JSON evidence inventory]
  E --> F[Manual review]
```

The inventory records references exactly as observed, rather than resolving them into external targets. It excludes `javascript:` and `data:` references from the link list.

## Quick start

**Requirements:** Python 3.9 or newer, Git and Bash on Linux. Kali Linux, Parrot OS and Debian/Ubuntu use the following package names. Authenticate with GitHub if the repository is private.

```bash
sudo apt update
sudo apt install -y git python3 python3-venv
git clone https://github.com/2002ABHISHEK/scorpion-x.git
cd scorpion-x
bash run.sh --help
```

Use `bash run.sh` from the cloned repository; the launcher resolves its own working directory. It does not modify system settings or invoke sudo.

### Interactive JSON export

Run the Evidence Ledger edition directly in your Linux terminal:

```bash
python3 scorpion_report.py
```

The terminal displays **Made by: ABHISHEK JYANT (Evidence Ledger edition)** and asks for a local HTML filename and a JSON output filename. Press Enter at the output prompt to use `scorpion-report.json`. The program reports the saved file's absolute path when export completes. It prevents accidentally overwriting the input HTML file.

## Command reference

| Argument | Purpose |
|---|---|
| `html_file` | Path to a UTF-8 HTML document saved locally. |
| `--json-output`, `-o` | Destination JSON file; defaults to `scorpion-report.json`. |
| `--help` | Display the command reference and the edition credit. |

```bash
bash run.sh sample.html --json-output scorpion-report.json
python3 -m json.tool scorpion-report.json
```

## Worked example

The repository includes [`sample.html`](sample.html), a synthetic example containing a local link and a reserved example mailbox.

Expected output shape:

```json
{
  "source": "sample.html",
  "mode": "offline",
  "links": ["/about"],
  "declared_email_links": ["demo@example.invalid"],
  "declared_phone_links": []
}
```

### Report schema

| Field | Type | Meaning |
|---|---|---|
| `source` | String | Local input filename. |
| `mode` | String | Processing mode (`offline`). |
| `links` | Array of strings | Observed URL references, deduplicated and sorted. |
| `declared_email_links` | Array of strings | Explicit email link values in the input. |
| `declared_phone_links` | Array of strings | Explicit phone link values in the input. |

This format is suitable for attaching to a local review report, not for asserting that every link exists or that every contact is current.

## Terminal interface

<img src="scorpion-maintainer.svg" alt="Scorpion-X Evidence Ledger — maintainer attribution" width="100%">

### Maintainer-supplied terminal preview

<img src="scorpion-terminal-current.webp" alt="Scorpion terminal screenshot supplied by Abhishek Jyant" width="100%">

*Screenshot supplied by Abhishek Jyant, showing the historical Scorpion terminal interface with his updated display credit. The Evidence Ledger exporter documented above uses the local-file workflow.*

<details>
<summary><strong>Original Scorpion terminal screenshot (archive)</strong></summary>

![Original Scorpion Linux interface](scorpion-terminal.webp)

The historical screenshot is retained without altering its original creator credit. The new Evidence Ledger edition is maintained by Abhishek Jyant.

</details>

## Repository structure

| File | Function |
|---|---|
| `scorpion_report.py` | Local HTML inventory and JSON exporter. |
| `scorpion.py` | Supplied historical implementation and original attribution. |
| `run.sh` | Linux launcher for the offline exporter. |
| `sample.html` | Synthetic demonstration input. |
| `banner.svg` / `scorpion-maintainer.svg` | Project and maintainer banners. |
| `scorpion-terminal-current.webp` | Maintainer-supplied terminal preview. |
| `scorpion-terminal.webp` | Original terminal screenshot, preserved for provenance. |
| `index.html` | Static local documentation preview. |

## Interpretation and limitations

- The JSON exporter reports only explicit HTML attribute values. It does not verify whether a reference resolves, discover hidden endpoints or infer ownership.
- Visible text email patterns, script-generated links and dynamic DOM state are outside the current exporter's scope.
- A repeated attribute is deduplicated, so the report is not a count of occurrences.
- Review results for unnecessary personal information before sharing them.

## Attribution

The supplied historical program and screenshot contain the credit **Made by: SANTOSHI**. Abhishek Jyant maintains the Evidence Ledger edition and its repository documentation, local JSON exporter and branding. Original credits are retained; confirm underlying redistribution rights before public release. See [`ATTRIBUTION.md`](ATTRIBUTION.md).

## Troubleshooting

| Symptom | What to check |
|---|---|
| Repository is not found | Confirm the URL and authenticated access to this private repository. |
| `python3: command not found` | Install Python 3 with your Linux distribution's package manager. |
| File not found | Check the filename, extension and working directory. Quote paths containing spaces. |
| Output is unexpected | Retry with the provided synthetic sample or a known local input. |



## Development roadmap

- Add unit tests for malformed HTML and duplicate attributes.
- Introduce a versioned JSON schema and local report-validation tests.
- Add optional privacy-preserving redaction and aggregate-only exports.

## Contribution guide

1. Fork or create a development branch if you have repository access.
2. Describe your change and the intended behavior.
3. Add small, deterministic local test fixtures and avoid real user data.
4. Test the relevant workflow and update the documentation before opening a pull request.

## Responsible use

Operate only with data and systems you are authorized to access. Keep sensitive information out of issue reports, screenshots, sample files and shared reports. The documented local utilities do not perform external network assessments.

## License

This repository contains the **MIT License** in [`LICENSE`](LICENSE). MIT applies to code and contributions for which the licensor holds rights; third-party materials retain their original notices and terms. See the attribution notes where applicable.

<div align="center">

**Built for reproducible learning, careful evidence handling and responsible research.**

[GitHub profile](https://github.com/2002ABHISHEK) · [CYBER//ARSENAL](https://github.com/2002ABHISHEK/cyber-arsenal)

</div>

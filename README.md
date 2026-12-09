# The 72-Hour Zero-Capital $500 Playbook

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)
[![make.fun](https://img.shields.io/badge/make.fun-bounty-green.svg)](https://make.fun/competitions/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)

Entry for the make.fun bounty [The 72-Hour Zero-Capital $500 Playbook](https://make.fun/competitions/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4).

## What it does

`main.py` (Python 3.13, stdlib only) writes a tight, step-by-step playbook to `/output/entry.txt`: a solo developer with $0 upfront capital and an AI coding assistant earns a first $500 within 72 hours, paid on completion. Every step names the exact platform, the buyer and their pain, the deliverable, the price, and a copy-paste outreach script. The priced steps sum to exactly $500 ($150 + $100 + $100 + $100 + $50).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: repeated runs produce byte-identical output (988 chars, UTF-8, within the 1–1000 character gate).

## License

MIT — see [LICENSE](LICENSE).

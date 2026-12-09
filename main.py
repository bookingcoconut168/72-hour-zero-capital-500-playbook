#!/usr/bin/env python3
"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Stdlib only. Deterministic: same bytes on every run.
"""

import os

PLAYBOOK = (
    "H0-4 Fiverr: gig 'Fix your Shopify checkout in 24h' for stores losing "
    "sales at checkout. $150 on delivery. DM: 'Your checkout drops "
    "carts - I fix it in 24h for $150, pay when it works.'\n"
    "H4-16 Upwork: pitch SaaS founders with landing pages converting under 1%. "
    "Hero rewrite, $100. Proposal: 'Your headline buries the benefit - I "
    "rewrite it for $100, pay when it ships.'\n"
    "H16-36 Contra: offer course creators whose buyers never open email 1 a "
    "3-email welcome sequence, $100. DM: 'Buyers vanish after email 1 - I write "
    "3 welcome emails for $100, pay when they send.'\n"
    "H36-60 Upwork: pitch local businesses whose WordPress site loads in 5s+. "
    "Speed fix under 2s, $100. Proposal: 'Your site loads in 5s - I get it "
    "under 2s for $100, pay when PageSpeed passes.'\n"
    "H60-72 Fiverr: offer solo coaches drowning in spreadsheets a Notion CRM, "
    "$50. DM: 'Your clients live in 4 sheets - I build one CRM for $50, pay "
    "when it works.'\n"
    "Total: $150+$100+$100+$100+$50=$500 in 72h, $0 upfront, paid on completion."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAYBOOK)


if __name__ == "__main__":
    main()

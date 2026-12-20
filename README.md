# telephony-lab

Small experiments with phone numbers: E.164 normalisation, NANP parsing, and
plumbing between a DID and a webhook.

Everything here is dependency free and runs on plain Python 3.10+.

```bash
python3 e164.py "+1 (831) 300-2074"
python3 nanp.py +18313002074
```

## Why

Phone-number code is mostly edge cases: leading `+`, national prefixes in front of
`0`, extensions, and area codes that look valid but are not assigned. These helpers
are the small pieces I keep rewriting, so they live here.

# AI Launch IP and Ownership Lab

By Aventure Cloud

A fictional, offline, standard-library-only Python lab for the IP questions
to settle **before** launching an AI feature: who authored what, who owns the
output, what might infringe, and what the code licences require.

**Not legal advice.** This is a screening and record-keeping exercise. Real
authorship, ownership, infringement, and licence questions depend on facts,
contracts, and jurisdiction, and need qualified legal review.

## What it checks

- **Human authorship evidence** — original human material, selection and
  arrangement, revisions, documentation, named contributors. A prompt alone
  triggers an explicit `PROMPTS_ALONE_WARNING` and a WEAK verdict: paperwork
  cannot upgrade a prompt into authorship evidence.
- **Output ownership in writing** — written terms covering outputs and
  inputs, vendor claims on outputs (a CONFLICT), vendor training on inputs,
  and whether indemnity is addressed. Silence is a GAP, not a pass.
- **Infringement flags** — long verbatim excerpts, resemblance to a known
  work, trademarks/logos, real-person likeness, recorded licence, and
  whether a similarity review was done. Flags prompt review; they are not
  findings of infringement.
- **Code licence checks** — permissive (MIT, Apache-2.0, BSD, ISC) vs
  weak copyleft (LGPL, MPL, EPL) vs strong copyleft (GPL, AGPL) vs unknown,
  plus notice preservation and source-offer duties when distributing.
- **Combined gate** — READY / REVIEW / PAUSE. Ownership conflict, high
  infringement flags, or a strong-copyleft conflict in a proprietary
  distribution pause the launch.

## Run it

```bash
python3 scripts/demo.py
python3 scripts/eval_gate.py
~/.local/bin/uv run --with pytest python -m pytest -q
```

## Honest limits

- Offline simulation on fictional scenarios; no network, no model calls,
  no real works, people, or companies.
- Scores and verdicts are heuristics for triage and documentation, not
  legal determinations. Licence classification covers common licence names
  only and does not read licence text or resolve compatibility questions.
- It cannot tell you whether any real output infringes or who owns it.

## Layout

- `iplab/core.py` — the four checks and the combined gate
- `iplab/fixtures.py` — fictional scenarios
- `scripts/demo.py`, `scripts/eval_gate.py`
- `tests/test_iplab.py`

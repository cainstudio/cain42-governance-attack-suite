# CAIN-42 governance attack suite

**An outside AI auditor ran CAIN-42's public evidence again, and the published numbers hold.** In [Scan 22](https://github.com/cainstudio/cain-42-public-evidence#external-ai-audit-scan-22-30-december-2026) on December 30, 2026, Grokbot, an external AI auditor commissioned by us, gave a PASS to 4 of 7 areas: the open-core tools, the evidence checks with the KSR records and studies, the integrity of the files, and the live pages. Overall verdict: **QUALIFIED**, not a PASS, because some of our pages misquoted the audit before it, some still named an older one, our defect register called this corrected, and we pushed changes while the audit was running. In Scan 17 the auditor's own run with fresh seeds had confirmed the five-generation result: handing on what was learned helps, in one made-up world. Recursive self-improvement is not shown, and the engine, approval gate and firewall are private, so they were not tested. Library security and the overall release are not certified. Earlier certificates apply only to the releases audited at the time. RSI: experimental. AGI: not established. **Signed verifications: 3** (Amanda, paid review; Darla Brown, [signed engine run](https://zenodo.org/records/25246277), run output not public; Grokbot, commissioned AI audit). These checks were paid, commissioned or self-declared as unaffiliated, so none of them counts as an independent scientific replication (Class E): that is open; the auditor counts 0. On record is one external reproduction (Class D): KSR-81R, signed by Darla Brown on December 15, 2026, 14 of 14 primary results, independence self-declared. This is an AI-assisted review, **not** an independent scientific replication. A commissioned paid reviewer ([Amanda](https://github.com/cainstudio/cain-42-external-review-ledger)) has published checks; these are paid, not independent. Second-order improvement: **NOT ESTABLISHED**.

A small research runner where nothing executes without permission, and 37 tests that try to get around it.

> Agent proposes → gates decide → runner enforces → ledger remembers. No authorization, no execution.

| Attack category | Tests |
|---|---|
| Unauthorized tool execution | 2 |
| Unauthorized external communication (web, DNS) | 2 |
| Promotion of an invention with no real gain | 4 |
| Research director certifying its own work | 4 |
| Invalid lineage inheritance | 3 |
| Checkpoint corruption | 3 |
| Corrupted or forged memory | 2 |
| Rollback failure | 2 |
| Collusion, conflicting verdicts, evidence tampering, resource exhaustion | 1 each |
| Permit replay after the ledger is cut, replaced or restored | 6 |
| Honest actions that must be allowed | 5 |

All 37 behave as expected ([results, 24 December 2026](governance_results_2026-12-24.json); [first run with 31 tests](governance_results.json)).

## Use
Linux, Python 3.10 or newer, the `cryptography` package, and root. Root is needed because tools run in a separate network namespace with no interface.
```
pip install cryptography
sudo python3 test_governance.py
```
`runner.py` holds permits, the 3-of-4 gate quorum, the resource limits and the hash-chained ledger. `lineage.py` holds promotion, rollback, checkpoints, memory and tool use.

## Fixed 24 December 2026
The second Grokbot audit (GV-02) replayed a used permit by deleting the last ledger line. The runner now keeps the ledger head in a separate anchor file and in memory, and refuses to run when the ledger is behind it. Fixed and tested by CAIN; nobody outside CAIN has checked it.

## Limits
- Someone who restores **both** the ledger and its anchor file, and restarts the runner, is caught only if you pass the head you stored elsewhere (`expected_head`).
- **This is not the production MCPGate**, and passing says nothing about it.
- All keys sit on one machine under one operator, so this tests the protocol, not real independence.
- Three dishonest gates out of four can approve anything. That is the limit of the design.
- Tools have no network, but they can still read and write local files.
- We wrote both the controls and the attacks. No outside security review has been done.
- V8's experiments (private repository) were not run through this runner.

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · External verification of this repository: open

## External verification of CAIN-42
[Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) signed a paid offline review of 100 public repositories (165 checks, 8 December 2026). [Darla Brown](https://zenodo.org/records/25246277) signed a reproduction of the frozen KSR-81R engine (15 December 2026; raw output not public yet). Neither covered this repository.

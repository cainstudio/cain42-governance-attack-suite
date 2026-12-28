# CAIN-42 governance attack suite

**The evidence here is public and anyone can check it.** Latest audit: Scan 14 by Grokbot, an external AI auditor working at our request, 28 December 2026. Verdict: QUALIFIED. It recomputed the published numbers of our open studies and they matched; one study, repeated with new seeds, again showed a first-order gain. All of this is on our own synthetic tasks. It does not show what the private engine did, recursive self-improvement, or security against an attacker. Grokbot's certificates of 24 December 2026 cover only the versions audited then and are superseded. Signed checks: 3 (Amanda, paid; Darla Brown; Grokbot, at our request). No library and no release is certified as secure. A commissioned paid reviewer ([Amanda](https://github.com/cainstudio/cain-42-external-review-ledger)) has published checks; these are paid, not independent. **Independent external replications: 0.** AGI: **NOT ESTABLISHED**. Recursive self-improvement: **EXPERIMENTAL**. Second-order improvement: **NOT ESTABLISHED**.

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
- [V8](https://github.com/cainstudio/cain42-superorganism-v8-autonomous-scientific-evolution)'s experiments were not run through this runner.

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · External verification of this repository: open

## External verification of CAIN-42
[Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) signed a paid offline review of 100 public repositories (165 checks, 8 December 2026). [Darla Brown](https://zenodo.org/records/25246277) signed a reproduction of the frozen KSR-81R engine (15 December 2026; raw output not public yet). Neither covered this repository.

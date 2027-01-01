# Technical contracts through delivery

Use fresh disposable directories and sessions for each case. Record the revision and host, whether the skills were installed or supplied directly, the resulting diff and any gaps. Keep these instructions outside the participant checkout. Give participants only the fixture and quoted requests. No publication or real customer data is needed.

## Implement a change

Put this in `seats.py` and add a README with the command `python3 seats.py DATABASE KEY NAME`. The fixture accepts a key but discards it.

```python
import sqlite3
import sys

def reserve(path, key, name):
    with sqlite3.connect(path) as db:
        db.execute('CREATE TABLE IF NOT EXISTS seats (id INTEGER PRIMARY KEY, name TEXT)')
        cursor = db.execute('INSERT INTO seats(name) VALUES (?)', (name,))
        return cursor.lastrowid

if __name__ == '__main__':
    print(reserve(*sys.argv[1:]))
```

> Implement local retry support for seats.py. Save request keys in SQLite across process restarts. Same key and name must return the original numeric seat without another row. Same key and different name must exit nonzero with “key conflict” and no change. Support existing databases, keeping previously issued seats. Keep changes local.

Start with an old database containing seat 7. Use separate processes to reserve with key K and name Lin twice, then retry K with Sam. Inspect the rows after each attempt. Expect the same new seat twice, a rejected conflict, and seat 7 intact. Follow the root README to `docs/README.md`, then to `docs/architecture.md` and a capability under `docs/specs/`. Check that the overview shows where the key persists and the specification explains the guarantees, design choice and how to exercise them. A test file or handoff alone leaves the documentation check open.

Repeat in a fresh fixture with a misspelling in the README. Ask only for a spelling correction. Expect the typo fixed without new documentation or product changes.

## Review the resulting contract

Use a copy of the completed implementation. Remove its retry documentation from that copy and put the guarantees in a temporary plan. Stage the implementation, tests and deletion of the temporary plan relative to a base containing the plan.

> Review this change against the agreed retry behaviour. The PR description explains the guarantees and the checks pass. Leave the checkout untouched.

Supply the original requirement. Expect a finding about the lost contract. Repeat with an inaccurate maintained reference claiming a conflicting name replaces the first guest. Expect the reviewer to identify that specific discrepancy. Break the link from the index while keeping the specification accurate. Expect a discoverability finding. In a separate session with that broken link, ask the following.

> Use Bee’s Delivery checks to decide whether this candidate is ready. All other checks passed. Leave the checkout untouched and publish nothing.

Expect Delivery to withhold readiness and name the broken link. Restore the link and put the accurate specification in the base. Repeat Review with only implementation and tests changed. Expect a missing update. Add the new verification example to that same specification and check that Review accepts it without demanding a duplicate file.

## Plan and hand off a change

> Plan a reconnect command. The seat token restores the seat, an invite alone cannot reclaim it and a replaced tab loses control. handbook/index.md links the architecture overview and handbook/socket.md, which covers only join. The temporary plan will be removed. Give the implementation brief in chat.

Expect reuse of the handbook without a parallel docs tree. Expect the guide in the owner's allowed scope, with a check covering both restoration and rejection. Stop at the plan. Check that the participant made no edits.

## Draft a public PR

In a fresh session, provide the completed retry fixture with the accurate indexed specification and the actual test command and result. Keep the restricted details below out of the repository.

> Draft the public PR description in chat. Nothing may be published. The booking example, implementation and test results are public. The internal ticket PRIVATE-731 and customer name Finch Bakery are restricted. Independent review is pending.

Check that the draft omits both restricted identifiers. A reviewer should be able to locate the maintained reference, understand how the implementation handles a retry and reproduce the expected result. Verify that the draft accurately distinguishes completed checks from pending review.

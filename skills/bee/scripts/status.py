"""Read a temporary JSON projection of the existing plan from stdin. Never dispatch."""
import argparse
import json
import subprocess
import sys
from graphlib import TopologicalSorter


def read(*args):
    return subprocess.check_output(args, text=True, timeout=20).strip()


def revision(branch):
    read("git", "check-ref-format", f"refs/heads/{branch}")
    return read("git", "rev-parse", "--verify", "--end-of-options",
                f"refs/heads/{branch}^{{commit}}")


def pull(number):
    if type(number) is not int or number < 1:
        raise ValueError("expected a numeric PR")
    return json.loads(read("gh", "pr", "view", str(number), "--json",
                           "state,headRefOid,baseRefOid,headRefName,baseRefName,"
                           "statusCheckRollup,reviewDecision,latestReviews,isDraft"))


def observations(row, github):
    if row.get("hold"):
        yield row["hold"]
    if row["state"] == "pending":
        return
    try:
        base, head = revision(row["base"]), revision(row["branch"])
        if [base, head] != row.get("checked"):
            yield "recheck base/head"
        if "pr" in row:
            if not github:
                yield "PR unchecked"
                return
            pr = pull(row["pr"])
            expected = (row.get("target", row["base"]), row.get("source", row["branch"]), base, head)
            actual = (pr["baseRefName"], pr["headRefName"], pr["baseRefOid"], pr["headRefOid"])
            if expected != actual:
                yield "PR drift"
            if pr["state"] != "OPEN":
                yield "reconcile " + pr["state"]
            if pr["isDraft"]:
                yield "draft"
            if any(review["state"] == "CHANGES_REQUESTED" for review in pr["latestReviews"]):
                yield "review findings"
            if pr["reviewDecision"] in ("CHANGES_REQUESTED", "REVIEW_REQUIRED"):
                yield pr["reviewDecision"]
            checks = pr["statusCheckRollup"]
            if not checks:
                yield "no checks reported"
            for check in checks:
                status = check.get("conclusion") or check.get("state") or check.get("status")
                if status != "SUCCESS":
                    yield f"{check.get('name') or check.get('context')}: {status or 'unknown'}"
    except (subprocess.SubprocessError, OSError, KeyError, TypeError, ValueError):
        yield "revision or PR unavailable"


def report(plan, github=False):
    rows = plan["work"]
    active, limit = plan["active"], plan["limit"]
    if type(active) is not int or type(limit) is not int or min(active, limit) < 0:
        raise ValueError("use nonnegative worker counts")
    deps = {key: row.get("needs", []) for key, row in rows.items()}
    for key, parents in deps.items():
        if not isinstance(parents, list) or set(parents) - rows.keys():
            raise ValueError(f"invalid dependencies for {key}")
        if rows[key]["state"] not in ("pending", "working", "delivered"):
            raise ValueError(f"invalid state for {key}")
    lines = [f"Free slots: {max(0, limit - active)}. Advisory only."]
    clear = set()
    for key in TopologicalSorter(deps).static_order():
        row = rows[key]
        issues = [f"check {p}" for p in deps[key] if p not in clear]
        issues.extend(observations(row, github))
        if not issues and row["state"] == "delivered":
            clear.add(key)
        label = row["state"]
        if label == "pending":
            label = "held" if issues else "candidate"
        lines.append(f"{key} {row.get('owner', '-')} {label} | " + (", ".join(issues) or "check gates"))
    return lines


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--github", action="store_true", help="query gh for listed PRs")
    args = parser.parse_args()
    try:
        print(*report(json.load(sys.stdin), args.github), sep="\n")
    except (AttributeError, KeyError, TypeError, ValueError) as error:
        sys.exit(f"Invalid snapshot: {error}")

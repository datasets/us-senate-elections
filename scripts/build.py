"""Build data/ from MIT Election Lab's U.S. Senate statewide returns (archive/1976-2024-senate.csv).

Run: python3 scripts/build.py
"""
import collections
import csv
import os
import statistics

ROOT = os.path.join(os.path.dirname(__file__), "..")
ROUND = {"gen": "general", "pre": "general", "runoff": "runoff", "gen runoff": "runoff"}
# Georgia 1992 and 2008: MIT codes the November vote "pre" and the runoff "gen".
GA_RUNOFF_AS_GEN = {("1992", "GA"), ("2008", "GA")}
# Races whose source rows can't give a valid margin; kept, flagged, left out of the summary.
PROBLEMS = {
    (2002, "LA", False, "general"): "source mixes November and December runoff votes",
    (2014, "LA", False, "general"): "source mixes November and runoff votes; two runoff counts carry a stray leading 1",
    (2016, "LA", False, "general"): "source mixes November and December runoff votes",
    (2022, "AK", False, "general"): "ranked-choice: first-choice votes only; the decisive round is not in the source",
}


def num(v):
    return int(round(float(v)))


def write(name, header, rows):
    with open(os.path.join(ROOT, "data", name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(name, len(rows))


cands, total, states = [], {}, {}
votes_by = collections.defaultdict(collections.Counter)       # race -> candidate -> votes
lines_by = collections.defaultdict(collections.Counter)       # (race, candidate) -> party -> votes
for r in csv.DictReader(open(os.path.join(ROOT, "archive", "1976-2024-senate.csv"), encoding="utf-8")):
    stage = r["stage"].strip().lower()
    rnd = ROUND[stage]
    if (r["year"], r["state_po"]) in GA_RUNOFF_AS_GEN and stage == "gen":
        rnd = "runoff"
    special = r["special"] == "True"
    name = " ".join(r["candidate"].split())
    party = (r["party_simplified"] or "OTHER").title()
    votes, tv = num(r["candidatevotes"]), num(r["totalvotes"])
    cands.append([r["year"], r["state_po"], r["state"].title(), rnd, str(special).lower(), name, r["party_detailed"].strip(), party,
                  r["writein"].lower(), votes, tv, f"{100 * votes / tv:.2f}" if tv > 1 else "", r["unofficial"].lower()])
    k = (int(r["year"]), r["state_po"], special, rnd)
    states[r["state_po"]] = r["state"].title()
    total[k] = tv
    if name:  # blank names are scattered or other votes
        votes_by[k][name] += votes
        lines_by[(k, name)][party] += votes

cands.sort(key=lambda c: (int(c[0]), c[1], c[3], c[4], -c[9]))
write("senate-candidates.csv", ["year", "state_po", "state", "round", "special", "candidate", "party_detailed", "party", "writein", "votes", "total_votes", "vote_share_pct", "unofficial"], cands)

rows, margins = [], collections.defaultdict(list)
for k in sorted(votes_by):
    year, po, special, rnd = k
    tv, top = total[k], votes_by[k].most_common(2)
    uncontested = tv <= 1 or len(top) < 2
    party = lambda n: lines_by[(k, n)].most_common(1)[0][0] if n else ""  # party of the candidate's main ballot line
    n1, v1 = top[0]
    n2, v2 = top[1] if len(top) > 1 else ("", 0)
    note = PROBLEMS.get(k, "")
    valid = not uncontested and not note
    share = lambda v: f"{100 * v / tv:.2f}" if tv > 1 else ""
    m = 100 * (v1 - v2) / tv if not uncontested else None
    rows.append([year, po, states[po], rnd, str(special).lower(), tv if tv > 1 else "", n1, party(n1), share(v1), n2, party(n2), share(v2),
                 f"{m:.2f}" if m is not None else "", str(uncontested).lower(), note])
    if rnd == "general" and valid:
        margins[year].append(m)
write("senate-races.csv", ["year", "state_po", "state", "round", "special", "total_votes", "leader", "leader_party", "leader_share_pct",
                           "runner_up", "runner_up_party", "runner_up_share_pct", "margin_pct", "uncontested", "source_problem"], rows)
write("close-races-by-year.csv", ["year", "contested_races", "under_5_points", "over_20_points", "median_margin_pct"],
      [[y, len(m), sum(x < 5 for x in m), sum(x >= 20 for x in m), f"{statistics.median(m):.1f}"] for y, m in sorted(margins.items())])

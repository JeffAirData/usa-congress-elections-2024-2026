"""What was decided after the Nov 5, 2026 snapshot: races uncalled then and their final winner.

Data/processed/snapshot_2026_11_05/ keeps the three result tables as they were two days after the election.
Writes Data/processed/late_calls_2026.csv and adds a "late" block to summary_2026.json.
"""
from __future__ import annotations

import json

import pandas as pd

from build_dataset import OUT

SNAP = OUT / "snapshot_2026_11_05"


def main() -> None:
    rows = []
    o, n = pd.read_csv(SNAP / "house_districts_2026.csv"), pd.read_csv(OUT / "house_districts_2026.csv")
    m = o[~o.called][["state", "district"]].merge(n, on=["state", "district"])
    for r in m.itertuples():
        rows.append(dict(office="House", race=f"{r.state}-{r.district}", incumbent=r.incumbents,
                         incumbent_party=r.incumbent_parties, winner=r.winner, winner_party=r.winner_party,
                         flip=isinstance(r.label, str) and r.label.endswith("gain")))
    for f, key, office in [("senate_races_2026.csv", "race", "Senate"), ("governor_races_2026.csv", "state", "Governor")]:
        o, n = pd.read_csv(SNAP / f), pd.read_csv(OUT / f)
        for r in n[n[key].isin(o[~o.called][key])].itertuples():
            rows.append(dict(office=office, race=getattr(r, key), incumbent=r.incumbent, incumbent_party=r.incumbent_party,
                             winner=r.winner, winner_party=r.winner_party,
                             flip=r.incumbent_party != r.winner_party))
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "late_calls_2026.csv", index=False)
    s = json.loads((OUT / "summary_2026.json").read_text(encoding="utf8"))
    late = {}
    for office, d in df.groupby("office"):
        late[office] = dict(n=len(d), D=int((d.winner_party == "D").sum()), R=int((d.winner_party == "R").sum()),
                            flips_to_D=sorted(d[d.flip & (d.winner_party == "D")].race),
                            flips_to_R=sorted(d[d.flip & (d.winner_party == "R")].race))
    s["late"] = late
    (OUT / "summary_2026.json").write_text(json.dumps(s, indent=1, ensure_ascii=False), encoding="utf8")
    print(json.dumps(late, indent=1))


if __name__ == "__main__":
    main()

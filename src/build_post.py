"""Write the LinkedIn post drafts (Portuguese and English) from the same numbers as the page."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA, PUB = ROOT / "Data" / "processed", ROOT / "publication"
PAGE = "https://jeffairdata.github.io/usa-congress-elections-2024-2026/"
CODE = "https://github.com/JeffAirData/usa-congress-elections-2024-2026"


def main() -> None:
    s = json.loads((DATA / "summary_2026.json").read_text(encoding="utf8"))
    g = pd.read_csv(DATA / "house_groups_2024_2026.csv").set_index("group")
    mid = pd.read_csv(DATA / "midterm_president_party_change.csv")
    worst = mid.loc[mid.change.idxmin()]
    h24, h26, w = s["house_2024"], s["house_2026"], s["women"]
    loss = h24["R"] - h26["R"]
    rank = int((-mid.change > loss).sum()) + 1
    hs, ss = s["late"]["House"], s["late"]["Senate"]
    PUB.mkdir(exist_ok=True)
    (PUB / "post_pt.md").write_text(f"""Imagens: `docs/pt/img/01_nacional.png` a `07_mulheres_partido.png` (carrossel).

---

🗳️ A eleição de meio de mandato nos EUA terminou. Atualizei a análise com o resultado final, e a reta final trouxe novidades.

Em 5 de novembro, {hs['n']} cadeiras da Câmara e {ss['n']} do Senado ainda estavam em aberto. Desde então:
- Mississippi: Scott Colom venceu por cerca de 4.700 votos, oito dias depois da eleição. É o primeiro senador negro do estado desde a Reconstrução e o primeiro democrata do Mississippi eleito senador desde 1982.
- Alasca: Mary Peltola passou de 50% em primeira opção e virou a cadeira. Com Peggy Flanagan, são as primeiras mulheres indígenas eleitas para o Senado.
- Colorado: Lauren Boebert perdeu para Eileen Laubacher, almirante da reserva, por cerca de 3.400 votos.
- Das {hs['n']} cadeiras da Câmara decididas depois, {hs['D']} foram para os Democratas e {hs['R']} para os Republicanos, mas {len(hs['flips_to_D'])} viraram para os Democratas e {len(hs['flips_to_R'])} para os Republicanos.

O placar final:
- Câmara: {h24['D']} D x {h24['R']} R em 2024; agora {h26['D']} D x {h26['R']} R.
- Senado: {s['senate_before']['D']} D x {s['senate_before']['R']} R antes; agora {s['senate_2026']['D']} D x {s['senate_2026']['R']} R.
- Governadores: {s['gov_before']['D']} D x {s['gov_before']['R']} R antes; agora {s['gov_2026']['D']} D x {s['gov_2026']['R']} R.
- Os Republicanos perderam {loss} cadeiras na Câmara, a {rank}ª maior perda do partido do presidente desde 1946 (o recorde é {-int(worst.change)}, em {int(worst.year)}).

Na representação:
- Mulheres na Câmara: {g.loc['women','elected_2024']} eleitas em 2024 e pelo menos {g.loc['women','at_least_2026']} em 2026. As democratas foram de {w['D_2024']} para {w['D_2026']}; as republicanas, de {w['R_2024']} para {w['R_2026']}.
- Negros: de {g.loc['black','elected_2024']} para pelo menos {g.loc['black','at_least_2026']}. Hispânicos: de {g.loc['hispanic','elected_2024']} para pelo menos {g.loc['hispanic','at_least_2026']}. Indígenas: de {g.loc['native','elected_2024']} para {g.loc['native','at_least_2026']} na Câmara.
- LGBTQ+: de {g.loc['lgbtq','elected_2024']} para pelo menos {g.loc['lgbtq','at_least_2026']} na Câmara; Chris Pappas é o primeiro homem abertamente gay eleito senador.

Escolha um estado e veja cada distrito, 2024 x 2026:
{PAGE}pt/

Azul é Democrata, vermelho é Republicano. Os totais conferem com a apuração da AP de 13/12/2026.

Código e dados: {CODE}

#Eleições2026 #EUA #DadosAbertos #DataScience
""", encoding="utf8")
    (PUB / "post_en.md").write_text(f"""Images: `docs/img/01_nacional.png` to `07_mulheres_partido.png` (carousel).

---

🗳️ The U.S. midterms are over. I updated the analysis with the final results, and the last stretch brought news.

On November 5, {hs['n']} House seats and {ss['n']} Senate races were still uncalled. Since then:
- Mississippi: Scott Colom won by about 4,700 votes, eight days after the election. He is the state's first Black senator since Reconstruction and the first Mississippi Democrat elected to the Senate since 1982.
- Alaska: Mary Peltola passed 50% of first-choice votes and flipped the seat. With Peggy Flanagan, they are the first Native American women elected to the Senate.
- Colorado: Lauren Boebert lost to retired rear admiral Eileen Laubacher by about 3,400 votes.
- Of the {hs['n']} House seats decided later, {hs['D']} went to Democrats and {hs['R']} to Republicans, but {len(hs['flips_to_D'])} flipped to Democrats and {len(hs['flips_to_R'])} to Republicans.

The final score:
- House: {h24['D']} D vs {h24['R']} R in 2024; now {h26['D']} D vs {h26['R']} R.
- Senate: {s['senate_before']['D']} D vs {s['senate_before']['R']} R before; now {s['senate_2026']['D']} D vs {s['senate_2026']['R']} R.
- Governors: {s['gov_before']['D']} D vs {s['gov_before']['R']} R before; now {s['gov_2026']['D']} D vs {s['gov_2026']['R']} R.
- Republicans lost {loss} House seats, the {rank}{'th' if rank > 3 else {1: 'st', 2: 'nd', 3: 'rd'}[rank]} biggest loss for the president's party since 1946 (the record is {-int(worst.change)}, in {int(worst.year)}).

Representation:
- Women in the House: {g.loc['women','elected_2024']} elected in 2024 and at least {g.loc['women','at_least_2026']} in 2026. Democratic women went from {w['D_2024']} to {w['D_2026']}; Republican women from {w['R_2024']} to {w['R_2026']}.
- Black Americans: from {g.loc['black','elected_2024']} to at least {g.loc['black','at_least_2026']}. Hispanic Americans: from {g.loc['hispanic','elected_2024']} to at least {g.loc['hispanic','at_least_2026']}. Native Americans: from {g.loc['native','elected_2024']} to {g.loc['native','at_least_2026']} in the House.
- LGBTQ+: from {g.loc['lgbtq','elected_2024']} to at least {g.loc['lgbtq','at_least_2026']} in the House; Chris Pappas is the first openly gay man elected senator.

Pick a state and see every district, 2024 vs 2026:
{PAGE}

Blue is Democratic, red is Republican. The totals match AP's tally of Dec 13, 2026.

Code and data: {CODE}

#Midterms2026 #USPolitics #OpenData #DataScience
""", encoding="utf8")
    print("wrote publication/post_pt.md and post_en.md")


if __name__ == "__main__":
    main()

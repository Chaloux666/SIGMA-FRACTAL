# SIGMA-FRACTAL · Résultats du 14 décembre 2026

Michael Chaloux Stark · CSU–Ω · ΣΦΩ⟨∞⟩⧬ · 666111

### SIGMA-FRACTAL · Comptage multi-échelle

Rejeu local de src/sigma_fractal.py depuis main. Les comptages mesurés et exacts coïncident à toutes les échelles alignées pour chacune des profondeurs 1 à 6. Les nombres de cellules occupées sont respectivement 8, 64, 512, 4 096, 32 768 et 262 144.

```python
from src.sigma_fractal import occupied_cells, measured_box_counts, exact_box_counts
for d in range(1, 7):
    assert measured_box_counts(d) == exact_box_counts(d)
    assert len(list(occupied_cells(d))) == 8**d
```

Chaque paire de chiffres ternaires offre huit choix autorisés sur neuf. Fixer les k premières paires définit donc 8^k boîtes occupées, chacune avec 8^(d-k) descendants. Le rapport log(8)/log(3) décrit la limite du tapis. Les six niveaux testés ne permettent aucune inférence sur les marches de SIGMA.

[Accueil](README.md) · [Laboratoire](https://github.com/Chaloux666/michael-chaloux-stark)

# Is the recovery real?

**A case study in AI business analysis.** Real public accounts of 97 French departments, 2012-2025. The client is fictional.

## The question

In 2025, the savings of French departments rose again after two bad years. A ministry adviser asks: *"Can we stop worrying?"*

## The short answer: no

| | 2022 | 2024 | 2025 |
|---|---|---|---|
| Gross saving | 12.85 bn € | 5.41 bn € | 7.63 bn € |
| Saving rate | 15.8% | 6.7% | 9.1% |
| Departments below the 7% alert | 1 | **42** | **21** |

Savings rose by 2.22 bn € in 2025. Property transfer tax, which follows house sales, rose by **2.37 bn €**. All else equal, without that rebound savings would have **fallen by 0.15 bn €**.

The departments did not repair the engine. The road went downhill.

## What if house sales slow down again?

| Fall in property transfer tax | Departments below the alert |
|---|---|
| none | 21 of 97 |
| 10% | 34 |
| **20%** | **52, more than half** |
| 30% | 60 |

A 20% fall is not an extreme scenario: this tax fell by about a third between 2022 and 2024.

## The recommendation

Do not watch 97 departments the same way.

| Group | Departments | What to do |
|---|---|---|
| Below the alert two years running | 17 | Review now, one by one |
| Below the alert this year only | 4 | Ask what changed |
| Fine today, exposed to a 20% tax fall | 31 | Agree now on what would be cut or postponed |
| No alert | 45 | Yearly check |

The third group is the useful one. No current report shows it as a risk, because its figures are still good.

## Read the case

1. [Questions to the client](docs/01_questions_to_the_client.md)
2. [Traps in the public file](docs/02_traps.md)
3. [Method, limits and next steps](docs/03_method_and_limits.md)
4. [Amazon Quick Sight kit: dashboard, agent, 20 test questions](quicksight/)

## Run it

Download "ofgl-base-departements" in Parquet format from [data.gouv.fr](https://www.data.gouv.fr/datasets/comptes-des-departements-2012-2025) and save it as `data/ofgl-base-departements.parquet`, then:

```bash
pip install -r requirements.txt
python src/build.py
python src/analyse.py
python src/expected_answers.py
pytest
```

Source: OFGL, from DGFiP accounts, via data.gouv.fr. This work is not affiliated with or endorsed by them. Amounts are in current euros. The dashboard and the agent are specified and ready to load, not deployed yet.

*Majoie Koutohounou, AI Business Analyst*

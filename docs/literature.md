# ELMFIRE: research and citation context

The 2013 model paper establishes the numerical formulation and calibration approach. Treat later operational products and WUI extensions as versioned developments, rather than assuming they are all features of that original paper.

## Reviewed starting points

- [User guide](https://elmfire.io/)
- [Upstream source](https://github.com/lautenberger/elmfire)
- [Berkeley software and WUI extension context](https://firelab.berkeley.edu/software/)

## Seed publications

These are the explicit starting works for the network below. They include model
descriptions and selected later applications or evaluations, where listed.

- [Wildland fire modeling with an Eulerian level set method and automated calibration](https://doi.org/10.1016/j.firesaf.2013.08.014) — Chris Lautenberger (2013).
- [Mapping areas at elevated risk of large-scale structure loss using Monte Carlo simulation and wildland fire modeling](https://doi.org/10.1016/j.firesaf.2017.04.014) — Chris Lautenberger (2017).

## Search scope and coverage

Source review: **2026-12-04**. Metadata retrieved: **2026-12-04T18:27:27.878324+00:00**.

Discovery used model names, developer documentation and primary publication titles.
The reproducible citation search resolves the listed seeds in OpenAlex, retrieves
their indexed references, and pages through every result of `filter=cites:SEED_ID`.
Crossref DOI lookups additionally preserve deposited reference lists in the JSON.

| Seed | OpenAlex references | Crossref deposited references | Citing records captured / query total |
| --- | ---: | ---: | ---: |
| [2013 · W1967370340](https://openalex.org/W1967370340) | 24 | 31 | 98 / 98 |
| [2017 · W2612820046](https://openalex.org/W2612820046) | 22 | 41 | 30 / 30 |

Across these seeds: **44 distinct indexed references**,
**119 distinct indexed citing works**, and **173 directed citation edges**.

This is a **one-hop citation neighborhood**, not an exhaustive bibliography of the
model or a recursive expansion of every cited paper. Zero references means no
references were supplied by that index, not that the source has no bibliography.
OpenAlex headline citation counts may differ from its retrievable query results;
both values are retained in the snapshot. Non-DOI reports, manuals, unresolved
references and recently published works may be missing. Crossref references are
deposits and are not all resolved to OpenAlex graph nodes.

Citation links are index assertions. They do not establish that a paper used the
simulator, independently validated it, or endorsed its performance. Check the
original source and tested configuration before using a work as scientific evidence.

## Download the complete captured records

- [Indexed references (CSV)](research/references.csv)
- [Indexed citing works (CSV)](research/citing-works.csv)
- [Seeds, works, directed edges, counts and Crossref reference deposits (JSON)](research/citation-network.json)

The CSVs contain all unique OpenAlex works captured in each direction; the JSON
preserves which seed cites, or is cited by, each work. Crossref-only reference
strings appear in the JSON rather than being silently omitted or guessed.

## A sample of recent citing literature

The following is an automatically selected discovery sample of up to eight records,
ordered by publication year and title. It is not a quality ranking or a manually
verified list of model applications. The downloads retain the complete captured set.

- [Tracking the efficacy of prescribed burns in three phases: fuel removal, wildfire mitigation, and vegetation recovery](https://doi.org/10.5194/isprs-archives-xlix-b3-2026-987-2026) — Tianjia Liu; Kento Otobe; Makoto Kelp (2026).
- [Simulations of firebrand-driven fire spread in landscape-scale Wildland-Urban-Interface (WUI) and urban conflagration models](https://doi.org/10.1016/j.firesaf.2026.104686) — Yiren Qin; Dwi M. J. Purnomo; Maria Theodori; Maryam Zamanialaei; Chris Lautenberger; Michael J. Gollner; Arnaud Trouvé (2026).
- [Simulations of firebrand ignition in landscape-scale fire spread models](https://doi.org/10.1016/j.firesaf.2026.104792) — Yiren Qin; Arnaud Trouvé (2026).
- [Simulating forest fires in Uttarakhand: Uncovering the role of meteorological variables](https://doi.org/10.1007/s12040-025-02723-x) — Leena Khadke; Sandipan Mukherjee; Subimal Ghosh (2026).
- [Short-term forecasting of wildfire spread: A network epidemiology approach](https://doi.org/10.48550/arxiv.2609.14951) — Indrila Ganguly; Muhammad Ali; Swarnali Sanyal; Viney P. Aneja; Srijan Sengupta (2026).
- [Sensitivity of ELMFIRE to real-world input datasets for WUI fire modeling](https://doi.org/10.1016/j.firesaf.2026.104651) — Dwi M. J. Purnomo; Maryam Zamanialaei; Melanie Earle; Maria Theodori; Yiren Qin; Chris Lautenberger; Arnaud Trouvé; Michael J. Gollner (2026).
- [Rethinking fire resilience in the built environment: A comparative review of post-earthquake and WUI fires](https://doi.org/10.1016/j.firesaf.2026.104697) — Negar Elhami Khorasani (2026).
- [Reply on CEC1](https://doi.org/10.5194/egusphere-2026-5430-ac1) — Ye Liu (2026).

## Reuse and refresh

OpenAlex supplies its metadata under [CC0](https://docs.openalex.org/additional-help/faq).
Crossref bibliographic metadata is generally reusable; deposited reference strings
may have third-party terms. Article full text, figures, simulator code and model
datasets retain their own rights. No article full text or model data is included.

The reviewed seed catalog and explicit refresh script live in the
[administration repository](https://github.com/Burnament/administration-).
See its `docs/model-catalog.md` for the command, coverage gaps and review procedure.
Refresh does not run during site builds. [Model assumptions and integration status](model.md)
remain separate from bibliographic discovery.

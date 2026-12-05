<div class="eyebrow">BURNAMENT / ELMFIRE</div>

# ELMFIRE

**Level-set landscape spread.** The Eulerian Level set Model of FIRE spread tracks wildfire growth across geospatial landscapes. Chris Lautenberger developed the model; its applications include fire reconstruction, forecasting and landscape risk ensembles.

[Model guide](model.md){ .md-button .md-button--primary }
[Research & citations](literature.md){ .md-button }

## How this model works

An Eulerian level-set front propagates using configured surface and crown-fire relationships. The numerical front tracker and the empirical spread law are separate choices; record both for every experiment.

**Comparison context.** Results depend on fuel mapping, forcing and selected spread formulations. Do not infer resolved combustion or atmospheric feedback from the level-set solver. Separate baseline ELMFIRE from optional WUI extensions.

[Upstream documentation and software](model.md#authoritative-starting-points)

!!! info "Integration status · shared tools ready"
    This is the Burnament model integration repository, separate from upstream
    ELMFIRE. A pinned native/component smoke has executed locally; see [native setup](native.md). Historical benchmark adaptation and validation remain pending. The example below
    uses synthetic polygons and does not measure ELMFIRE skill.

[Run the contract example](getting-started.md) · [Read the shared contract](contract.md)

## From inputs to comparison

<div class="grid cards" markdown>

- **Discover & record**

    Stream or subset input assets. Preserve sources, licenses, citations and exact checksums.

- **Run & reproduce**

    Capture parameters, seed, code commit, container digest and execution environment.

- **Measure & inspect**

    Validate polygon snapshots, calculate area and perimeter, and retain QA with each run.

- **Connect & compare**

    Publish immutable bundles to a shared lake. Join standardized rows across model repositories.

</div>

## Synthetic interchange demonstration

The demonstration grows a square from 100 to 300 metres on a side. Its area increases
from 10,000 to 90,000 m² while its perimeter increases from 400 to 1,200 m.

![Synthetic perimeter versus area: three square snapshots with increasing area and perimeter.](assets/perimeter-area.svg)

[Inspect the example and QA](examples.md)

## What every model contributes

A model adapter supplies elapsed-time polygon snapshots in a declared projected CRS.
The shared layer produces comparable metrics and a provenance-preserving bundle.
The tournament analysis must also match scenario, observation time, resolution and
measurement conventions before drawing conclusions.

[Set up this model integration](getting-started.md) · [Data lake and operations](operations.md)

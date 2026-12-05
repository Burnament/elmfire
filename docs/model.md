# ELMFIRE: model and integration guide

The Eulerian Level set Model of FIRE spread tracks wildfire growth across geospatial landscapes. Chris Lautenberger developed the model; its applications include fire reconstruction, forecasting and landscape risk ensembles.

## Formulation and scientific context

An Eulerian level-set front propagates using configured surface and crown-fire relationships. The numerical front tracker and the empirical spread law are separate choices; record both for every experiment.

The 2013 model paper establishes the numerical formulation and calibration approach. Treat later operational products and WUI extensions as versioned developments, rather than assuming they are all features of that original paper.

## Inputs and outputs

**Inputs.** Aligned terrain, fuel and canopy rasters; weather and fuel moisture; ignition geometry and time; spread, crown-fire and spotting settings.

**Outputs.** Georeferenced arrival-time and fire-behaviour rasters. Convert an arrival field into elapsed-time burned-area polygons using explicit units, no-data rules and a documented cell inclusion convention.

## Scope and limitations

Results depend on fuel mapping, forcing and selected spread formulations. Do not infer resolved combustion or atmospheric feedback from the level-set solver. Separate baseline ELMFIRE from optional WUI extensions.

Published evaluation belongs to the scenario, implementation and observations tested.
The synthetic square example in this repository checks interchange mechanics; it is
not a ELMFIRE simulation or a measure of predictive accuracy.

## Obtain and verify the engine

Follow the upstream Linux installation guide, pin a release or commit, and build with the documented compiler, MPI and GDAL dependencies. Run an upstream verification case before preparing a tournament scenario.

**Access and rights.** The inspected revision `f4927b7` contains AGPL-3.0 text with Commons Clause v1.0 and separate commercial terms. Earlier EPL-2.0 descriptions do not describe this revision. See the [admin license review](https://burnament.github.io/administration-/licenses/). Verify the license and redistribution terms at the pinned revision and separately license input data.

These are upstream setup requirements, not an automated installation supplied here.
Keep the simulator separate from the shared Python contract package. The baseline
container currently runs contract tools only.

## Burnament adapter boundary

Use `elmfire` as the `model_id` in a genuine ELMFIRE run manifest. Keep
`model_id: synthetic` in the shared example so that a fixture cannot be mistaken for
model evidence. Record the engine version/commit, executable checksum, complete
configuration, hardware, runtime and input provenance for real runs.

1. Prepare the native inputs described above; retain source, access method, format,
   license, required citations, units and checksums. No model data is downloaded by
   this documentation update.
2. Run a documented upstream reference case and preserve its logs before adapting
   a tournament scenario. Record numerical resolution and any configuration changes.
3. Convert the native output to cumulative burned-area polygons at the requested
   elapsed seconds. Declare CRS, no-data handling, threshold, holes and boundary
   clipping. Never substitute an intensity or probability map for burned area.
4. Validate the resulting manifest and polygons with the [shared contract](contract.md),
   then return a provenance-preserving bundle through [coordination](coordination.md).

**Current implementation:** shared validation, polygon normalization and request/return
handling exist. A pinned native idealized smoke case now executes locally; see [native setup](native.md). A historical tournament adapter and scientific validation remain pending.

An existing [historical ELMFIRE raster importer](elmfire-import.md) stages arrival
rasters, but does not execute ELMFIRE or establish the archive’s provenance.

## Authoritative starting points

- [User guide](https://elmfire.io/)
- [Upstream source](https://github.com/lautenberger/elmfire)
- [Berkeley software and WUI extension context](https://firelab.berkeley.edu/software/)

[References and citing literature](literature.md) record the seed publications and
the scope of the citation search. Sources reviewed on 2026-12-04.

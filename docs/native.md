# Native execution and resource reporting

Current setup: **native-smoke-verified**. adapted idealized 64×64 constant-fuel smoke.

```sh
python automation/run_native.py --status
```
When a reviewed case and engine are available:

```sh
python automation/run_native.py --engine-root /path/to/pinned-engine --output results/native-001
```

The model-owned entry point uses administration's reviewed `automation/measure_native.py`
(`BURNAMENT_ADMIN_ROOT` can select that checkout). It records engine/executable/input
identities, wall and local process-tree CPU seconds, peak process RSS, declared
parameter dimensions and logical dataset/version counts. It preserves nonzero exits,
timeouts and missing expected outputs. Unknown effective defaults, GPU/remote costs,
training/preparation costs and transferred bytes remain unknown. Staged input size is
not the same as network transfer. Native runs are local ignored artifacts.

A successful smoke run does not establish model accuracy, a historical reconstruction
or eligibility for a leaderboard. `elmfire` remains unranked until native outputs are
converted with a reviewed observation operator, accepted by administration and scored
on a locked matched analytics campaign. Smoke cases are different workloads and
must not be ranked against each other by their raw timing.

Report a reviewed run's `accounting` under `manifest.parameters.accounting` before
normalization/receipt creation; never alter an accepted bundle. The
[analytics accounting policy](https://burnament.github.io/analytics/efficiency/)
defines separate simplicity, compute, data and predictive skill-yield boards.
Declared-only command-line/namelist inventories cannot earn an effective-parameter
rank. Review and complete the defaults/learned-parameter inventory first.

Use [data_supply](https://burnament.github.io/data_supply/) for bounded common
inputs and source receipts. Keep future FIRED geometry and completed-fire VASE
properties in evaluation, apart from predictive inputs.

## Reproduce the local idealized smoke

The ignored `.local/engine` checkout is pinned to `f4927b7ce68cb74eb0eb117085cc920782c8644e`. On the tested Apple ARM host, build from `build/linux/elmfire` with Homebrew MPI/GFortran and GDAL; the upstream `-unroll` flag was omitted because it caused a linker error. The successful make command used `FFLAGS=-O2 -frecord-marker=4 -ffree-line-length-none -cpp -ffpe-summary=none`, `ELMFIRE_FCOMPL_MPI_GNU=mpifort` and the upstream object list/preprocessor definitions. No solver source was changed.

`automation/prepare_smoke.py` generates the 64×64 constant-GR2 landscape and forcing rasters from `automation/smoke-namelist.in` into a fresh engine's `burnament-smoke-inputs`; it needs NumPy/rasterio. This is an idealized software case, not observed data. ELMFIRE writes its built-in fuel table at runtime. `config/native-case.json` runs 600 simulated seconds and requires arrival output. Run `python automation/run_native.py --output results/NEW-ID`. Existing files are preserved. The recorded run had 34 valid arrival cells, including 33 with positive arrival time. [Sanitized smoke receipt](https://github.com/Burnament/elmfire/blob/main/evidence/native-smoke.json) records measured costs and incomplete inventories; it is not an accepted tournament submission.

The pinned license is AGPL text plus Commons Clause, with separate commercial terms; see the admin license review before publishing an engine image or hosted service.

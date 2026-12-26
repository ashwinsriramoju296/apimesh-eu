# Day 8 - Track 10 Fork Rebrand Factory (2026-12-26)

Role: Open Source Product Engineer. 6 new forks into ashwinsriramoju296.

| # | Original | Licence | New name | Upgrade | Tests | Fork URL |
|---|----------|---------|----------|---------|-------|----------|
| 1 | astropy/astropy | BSD-3-Clause | Stellaris EU | eu_upgrade/observatory_scheduler.py (airmass + observation windows) | 6/6 pass | https://github.com/ashwinsriramoju296/stellaris-eu |
| 2 | pvlib/pvlib-python | BSD-3-Clause | HeliosGrid EU | eu_upgrade/tariff_shaper.py (time-of-use bill + self-consumption) | 6/6 pass | https://github.com/ashwinsriramoju296/heliosgrid-eu |
| 3 | openai/whisper | MIT | VoxForge EU | eu_upgrade/transcript_cleaner.py (EU PII redaction + merge) | 6/6 pass | https://github.com/ashwinsriramoju296/voxforge-eu |
| 4 | scikit-image/scikit-image | API NOASSERTION; LICENSE.txt clears BSD-3-Clause, BSD-2-Clause, MIT per-file | Luminara EU | eu_upgrade/roi_tile_planner.py (overlapping tiles + locate) | 6/6 pass | https://github.com/ashwinsriramoju296/luminara-eu |
| 5 | fastapi/fastapi | MIT | ApiMesh EU | eu_upgrade/rate_window.py (per-key sliding window limiter) | 6/6 pass | https://github.com/ashwinsriramoju296/apimesh-eu |
| 6 | streamlit/streamlit | Apache-2.0 | DataView EU | eu_upgrade/kpi_frames.py (KPI delta and totals) | 6/6 pass | https://github.com/ashwinsriramoju296/dataview-eu |

Tests ran locally: python3 -m unittest discover per repo, 36 tests total, all pass.
Each fork has: EU-REBRAND.md (licence notice kept whole), upgrade module + test, Dockerfile, config.json.

Commits per repo (EU-REBRAND.md / upgrade / deploy):
- stellaris-eu: a07f2717664ea86b56d004be65a29b15dea11d17 / 66557c587c40d0fc7f193ed16f5c9be769b4da80 / 08697ca0441009e6977a3022423ebebb50613854
- heliosgrid-eu: 2ed6f331a265dde9bfea9c91ce97846224107f2c / accac52b65e36c44bd488a5b21187f3fa89da5b8 / 2dc43570b804b16a20a2064639de1056a7a0fe9c
- voxforge-eu: cd5156648ff41cea12eedc0f36db1cbc8e4bfbce / 3c2c11674832d13190658a9ddb3a2104f42d796e / 436e90600679606235cf091deeeed6968eebae7a
- luminara-eu: 8d81af1c2137197ac0a823bceeff7086c69c8e23 / 02eeedc827b97a5b26ace3c0f2e60164ca52e856 / 9c21548c9505db320bf92dd2c8430fbf0bd0028b
- apimesh-eu: 2ea1aea707a4d5b70804989d4e70ba9ed27d0c81 / 8c124bf7d67e2b705e82959de6d7cc15707c811b / fc788f95e90945e493e6d0decc330c78da2cf843
- dataview-eu: d012b659bd7248e5d9a3fd084a7436f5497f6b6e / c922e4fb4a01a4efd5978b32c044dbd314247aa5 / ba2b531194e0443aafc8efc50ca8ac786349d700

Upstream contributions: none required. All six licences are permissive (MIT, Apache-2.0, BSD-3); each EU-REBRAND.md states the notice is kept whole and original authorship is not claimed.

Skipped:
- opencv/opencv (Apache-2.0): account already has an earlier fork computer-vision-eu (2026-07-26). GitHub allows one fork per repo per account.
- ggml-org/llama.cpp (MIT): account already has an earlier fork llm-runtime-eu (2026-12-25).
- pydantic/pydantic (MIT): account already has an earlier fork data-validation-eu (2026-12-24).
- Not used from pool: plotly/dash, huggingface/transformers, apache/arrow.

BLOCKED-TOOL: Docker daemon not available, so no Docker image build or push was run for any of the six Dockerfiles.

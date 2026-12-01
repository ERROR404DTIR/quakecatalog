# QuakeCatalog

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-none-16A34A) ![License](https://img.shields.io/badge/license-MIT-blue)

<p align="center"><img src="assets/banner.svg" alt="QuakeCatalog animated banner" width="100%"></p>

QuakeCatalog turns an earthquake event CSV into a compact, reproducible summary. It validates coordinates and measurements, then reports descriptive statistics without querying a live service.

## Features
- Validates timestamps, latitude, longitude, depth and magnitude fields.
- Calculates magnitude and depth summaries.
- Groups events into configurable fixed magnitude bands.
- Lists the largest events and reports skipped malformed rows.

## Quick start
Python 3.10+; Python standard library only.

```bash
python3 main.py events.csv
python3 main.py events.csv --json
python3 main.py --self-test
python3 -m unittest discover -s tests -v
```

## Input and output
CSV columns: time,latitude,longitude,depth_km,magnitude. Timestamps should be ISO 8601. Invalid rows are reported and excluded from calculations.

## Scope
This is a catalog summarizer, not an earthquake forecast, alert system or hazard assessment. It does not infer risk for a location.

## Layout
- `main.py` - command-line application.
- `tests/test_main.py` - synthetic regression tests.
- `assets/banner.svg` - lightweight animated project graphic.
- `.github/workflows/tests.yml` - automated test workflow.

## Contributing
Include a small synthetic fixture and an expected result with bug reports. Keep processing local and add regression tests for new behavior.

## License
MIT. See [LICENSE](LICENSE).

More projects and notes: [error404dt.ir](https://error404dt.ir).

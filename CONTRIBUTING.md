# Contributing Your Country's Clean-Energy Standard (5-Minute PR Guide)

Local solar, BESS, wind, and microgrid engineers know their national building, fire, electrical, and SLD rules best!

## How to Add or Update a Country Pack

1. Copy `standards/GLOBAL_IEC.json` to `standards/<ISO2>_<Country>.json` (e.g., `standards/ID_Indonesia.json`, `standards/DE_Germany.json`).
2. Fill in your official national authorities, electrical limits (`max_total_vdrop_pct`, grid voltage/frequency), fire-safety rooftop setbacks (`perimeter_setback_m`, `walkway_width_m`), structural roof dead-load & wind-speed limits, `supported_technologies` (`solar_pv`, `bess`, `wind`, `small_hydro`, `biomass`, `hybrid_microgrid`), and `sld_stages`.
3. Run the automated validator:
   ```bash
   python scripts/validate_standards.py
   ```
4. Open a Pull Request citing the public code clauses (never paste copyrighted full PDF text — reference clause numbers and engineering thresholds only).

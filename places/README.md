# Nearby populated places for MSFS VFR Bridge

Derived from [GeoNames allCountries](https://download.geonames.org/export/dump/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The same licence applies to these tiles. GeoNames does not endorse this project.

The generator selects inhabited places and neighbourhoods, rounds centre coordinates and groups rows by overlapping two-degree cells. Each row contains a name, latitude and longitude. A nearby centre is an approximate label for a simulator crossing. It does not establish municipal boundaries.

Run python3 build_places.py from the repository root to regenerate. The scheduled job runs on the first day of each month at 04:47 UTC.

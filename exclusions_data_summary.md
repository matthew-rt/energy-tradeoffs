# Exclusions Data Summary

Comparison of required data from `list_of_exclusions.md` against files in `datasources/`.

| Exclusion Type | Required Data | Status | Files Found |
|----------------|---------------|--------|-------------|
| Protected habitats | SPA/Ramsar/SSSI data | Present | `Special_Protection_Areas_England/Scotland/Wales.geojson`, `Ramsar_England/Scotland/Wales.geojson`, `Sites_of_Special_Scientific_Interest_*_England/Scotland/Wales.geojson`, `Special_Areas_of_Conservation_England/Scotland/Wales.geojson` |
| Slopes >15 degrees | OS topographical map (terr50) | Present | `terr50_gagg_gb/` folder |
| National Landscapes | National Parks, AONBs | Partial | `National_Parks_England.geojson`, `National_Parks_Scotland.geojson`, `National_Parks_Wales.geojson`, `Areas_of_Outstanding_Natural_Beauty_England.geojson` (AONB is England only - Scotland uses "National Scenic Areas", Wales uses "Areas of Outstanding Natural Beauty" but file not present) |
| Housing | osopenuprn file | Present | `osopenuprn_202601_gpkg/` folder |
| Public green space | OS opgrsp file | Present | `opgrsp_essh_gb/` folder |
| Roads | oproad_essh_gb | Present | `oproad_essh_gb/` folder |
| Airports | hotosm_gbr_airports_polygons | Present | `hotosm_gbr_airports_polygons_geojson.geojson` |
| Woodland | National forest inventory | Present | `National_Forest_Inventory_GB_2024.geojson` |
| Listed buildings | Listed building geojson | Present | `listed-buildings.geojson` |
| Green belt | Green belt file | Present | `England_Green_Belt_2024_25/` folder (England only - Green Belt is an England-specific policy) |
| Waterbodies | Waterbodies folder with geopackage | Present | `waterbodies/data/uklakes_v3_6_poly.gpkg` |

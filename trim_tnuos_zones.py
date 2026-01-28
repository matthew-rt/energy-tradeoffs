import geopandas as gpd
from shapely.validation import make_valid

# File paths
tnuos_path = 'mapdata/tnuosgenzones_geojs.geojson'
gbr_path = 'mapdata/GBR_adm/GBR_adm0.shp'
output_path = 'mapdata/tnuosgenzones_trimmed.geojson'

print("Loading TNUOS zones...")
tnuos = gpd.read_file(tnuos_path)
print(f"Loaded {len(tnuos)} TNUOS zones")
print(f"TNUOS CRS: {tnuos.crs}")

print("\nLoading GB boundary...")
gb_boundary = gpd.read_file(gbr_path)
print(f"GB boundary CRS: {gb_boundary.crs}")

# Reproject GB boundary to match TNUOS if needed
if tnuos.crs != gb_boundary.crs:
    print(f"\nReprojecting GB boundary from {gb_boundary.crs} to {tnuos.crs}")
    gb_boundary = gb_boundary.to_crs(tnuos.crs)

# Fix invalid geometries
print("\nFixing invalid geometries...")
tnuos['geometry'] = tnuos['geometry'].apply(make_valid)
gb_boundary['geometry'] = gb_boundary['geometry'].apply(make_valid)

# Clip TNUOS zones to land area
print("\nClipping TNUOS zones to land area...")
tnuos_trimmed = gpd.clip(tnuos, gb_boundary)
print(f"Trimmed {len(tnuos_trimmed)} TNUOS zones")

# Save the result
print(f"\nSaving trimmed zones to {output_path}...")
tnuos_trimmed.to_file(output_path, driver='GeoJSON')
print("Done!")

# Show before/after comparison
print("\n=== Summary ===")
print(f"Original total area: {tnuos.geometry.area.sum():.2f}")
print(f"Trimmed total area: {tnuos_trimmed.geometry.area.sum():.2f}")
print(f"Area removed: {tnuos.geometry.area.sum() - tnuos_trimmed.geometry.area.sum():.2f}")

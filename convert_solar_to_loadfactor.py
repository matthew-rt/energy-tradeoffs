"""
Convert solar yield (kWh/kW/day) to load factor by dividing by 24
"""
import rasterio
import numpy as np

input_path = "datasources/Solar Yield/United-Kingdom_GISdata_LTAy_AvgDailyTotals_GlobalSolarAtlas-v2_GEOTIFF/PVOUT.tif"
output_path = "datasources/Solar Yield/solarloadfactor.tif"

with rasterio.open(input_path) as src:
    data = src.read(1)
    profile = src.profile.copy()

    # Convert to load factor by dividing by 24
    load_factor = data / 24.0

    # Print stats
    valid_data = load_factor[~np.isnan(load_factor)]
    print(f"Load factor stats:")
    print(f"  Min: {np.min(valid_data):.4f}")
    print(f"  Max: {np.max(valid_data):.4f}")
    print(f"  Mean: {np.mean(valid_data):.4f}")

# Write output
with rasterio.open(output_path, 'w', **profile) as dst:
    dst.write(load_factor, 1)

print(f"\nSaved to {output_path}")

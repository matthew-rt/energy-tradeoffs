import rasterio
import numpy as np

# Open the solar yield GeoTIFF file
with rasterio.open(
    "datasources/Solar Yield/United-Kingdom_GISdata_LTAy_AvgDailyTotals_GlobalSolarAtlas-v2_GEOTIFF/PVOUT.tif"
) as src:
    # Print resolution
    print(f"Resolution: {src.res}")

    # Read the data
    data = src.read()
    print(src.nodata)
    # Calculate and print statistics
    # Mask out nodata values - use isnan for NaN nodata values
    if src.nodata is not None and np.isnan(src.nodata):
        valid_data = data[~np.isnan(data)]
    elif src.nodata is not None:
        valid_data = data[data != src.nodata]
    else:
        valid_data = data.flatten()

    print(f"Maximum: {np.max(valid_data)}")
    print(f"Minimum: {np.min(valid_data)}")
    print(f"Average: {np.mean(valid_data)}")

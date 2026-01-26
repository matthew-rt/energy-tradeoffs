import numpy as np
import rasterio
import matplotlib.pyplot as plt

DEMfile = "datasources/Slope/mergedUKDEM.tiff"


def calculate_slope(dem_array, cellsize):
    # Calculate the gradient in the x and y directions
    dzdx = np.gradient(dem_array, axis=1) / cellsize
    dzdy = np.gradient(dem_array, axis=0) / cellsize

    # Calculate the slope in radians
    slope_radians = np.arctan(np.sqrt(dzdx**2 + dzdy**2))

    # Convert slope to degrees
    slope_degrees = np.degrees(slope_radians)

    return slope_degrees


# open the DEM file, read the data, and process the gradient
with rasterio.open(DEMfile) as dem_src:
    dem_array = dem_src.read(1)  # Read the first band
    nodata = dem_src.nodata
    cellsize = dem_src.res[0]  # Get cell size from raster metadata

    # Mask NoData values
    if nodata is not None:
        dem_array = np.where(dem_array == nodata, np.nan, dem_array)

    slope_array = calculate_slope(dem_array, cellsize)

    # Restore NoData values in output
    if nodata is not None:
        slope_array = np.where(np.isnan(slope_array), nodata, slope_array)

    # Save the slope array to a new GeoTIFF file
    slope_meta = dem_src.meta.copy()
    slope_meta.update(dtype=rasterio.float32, count=1)

    with rasterio.open(
        "datasources/Slope/slope_output.tiff", "w", **slope_meta
    ) as slope_dst:
        slope_dst.write(slope_array.astype(rasterio.float32), 1)

# Visualise the slope array
slope_display = np.where(slope_array == nodata, np.nan, slope_array) if nodata else slope_array
plt.figure(figsize=(10, 12))
plt.imshow(slope_display, cmap='terrain', origin='upper')
plt.colorbar(label='Slope (degrees)')
plt.title('Slope Map')
plt.show()

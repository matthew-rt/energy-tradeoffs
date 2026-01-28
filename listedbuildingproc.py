# %%
import geopandas as gpd

walesgpd = gpd.read_file("datasources/Listed Building/listedbuildings_wales.geojson")

print(walesgpd.head())

# %%
highclasswalesgpd = walesgpd.loc[
    (walesgpd["Grade"] == "I") | (walesgpd["Grade"] == "II*")
]
# %%
print(len(walesgpd))
# %%
print(len(highclasswalesgpd))
# %%
highclasswalesgpd.to_file(
    "datasources/Listed Building/listedbuildings_wales.geojson", driver="GeoJSON"
)
# %%

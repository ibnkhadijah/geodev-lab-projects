import geopandas as gpd

# 1. Loading the layers
wards = gpd.read_file("data/processed/wards.gpkg", layer="wards")
facilities = gpd.read_file("data/processed/facilities.gpkg", layer="facilities")

# 2. Reprojecting to UTM 31N (meters)
wards_utm = wards.to_crs(epsg=32631)
facilities_utm = facilities.to_crs(epsg=32631)

# 3. Creating the 2km buffers
facilities_buffer = facilities_utm.copy()
facilities_buffer["geometry"] = facilities_utm.buffer(2000)

# 4. Dissolving the buffers into a single shape
# This merges all the 2km circles into one big "reachable area"
reach = facilities_buffer.dissolve()

# 5. Subtracting the reach from the wards
# .difference() removes the parts of the wards that fall inside the 2km reach
outside = wards_utm.geometry.difference(reach.geometry.iloc[0])

# 6. Calculating the percentage of each ward that is outside the reach
wards_utm["pct_beyond_2km"] = (outside.area / wards_utm.area * 100).round(1)

# 7. Printing the results
print("\n--- Percentage of Ward Beyond 2km of a Facility ---")
print(wards_utm[["ward_name", "pct_beyond_2km"]])
import geopandas as gpd

# 1. Loading wards layer
wards = gpd.read_file("data/processed/wards.gpkg", layer="wards")
print("Original CRS:", wards.crs)

# 2. THE WRONG WAY: Calculating area in degrees (EPSG:4326)
# We will get a UserWarning about geographic CRS
wards["area_wrong"] = wards.area
print("\n--- Area in Degrees (Wrong) ---")
print(wards[["ward_name", "area_wrong"]].head(3))

# 3. THE RIGHT WAY: Reprojecting to UTM 31N (meters) and calculate area
wards_utm = wards.to_crs(epsg=32631)

# 4. Calculating the area in square meters, then dividing it by 1,000,000 for square kilometers
wards_utm["area_km2"] = (wards_utm.area / 1_000_000).round(2)
print("\n--- Area in Square Kilometers (Right) ---")
print(wards_utm[["ward_name", "area_km2"]].head(3))

# 5. Printing the total area
total_area = round(wards_utm["area_km2"].sum(), 1)
print(f"\nTotal area of Ibadan North: {total_area} km2")
import geopandas as gpd
import pandas as pd
import os

# --- NEW STEP: Creating the facilities GeoPackage from the raw CSV ---
# 1. Loading the CSV
fac_csv = pd.read_csv("data/raw/health_facilities.csv")

# 2. Converting it to a GeoDataFrame (longitude is X, latitude is Y)
# Note: We set crs="EPSG:4326" because the raw CSV is in degrees
facilities = gpd.GeoDataFrame(
    fac_csv, 
    geometry=gpd.points_from_xy(fac_csv["longitude"], fac_csv["latitude"]),
    crs="EPSG:4326"
)

# 3. Saving it to data/processed/ so we don't have to do this every time
os.makedirs("data/processed", exist_ok=True)
facilities.to_file("data/processed/facilities.gpkg", layer="facilities", driver="GPKG")
print("Successfully created data/processed/facilities.gpkg")
# -------------------------------------------------------------------

# 1. Loading the layers (Now this will work!)
wards = gpd.read_file("data/processed/wards.gpkg", layer="wards")
facilities = gpd.read_file("data/processed/facilities.gpkg", layer="facilities")

# 2. Reprojecting BOTH to UTM 31N (EPSG:32631) so we can measure in meters
wards_utm = wards.to_crs(epsg=32631)
facilities_utm = facilities.to_crs(epsg=32631)

# 3. Creating a 2000 meter (2km) buffer around each facility
facilities_buffer = facilities_utm.copy()
facilities_buffer["geometry"] = facilities_utm.buffer(2000)
print(f"\nBuffered {len(facilities_buffer)} facilities")

# 4. Spatialy Joining both: Match facilities to the wards they fall inside
joined = gpd.sjoin(
    facilities_utm, 
    wards_utm[["ward_name", "geometry"]], 
    how="inner", 
    predicate="within"
)

# 5. Counting the facilities per ward
counts = joined.groupby("ward_name").size().rename("facility_count").reset_index()

# 6. Merging the counts back onto the wards layer
wards_final = wards_utm.merge(counts, on="ward_name", how="left")

# 7. Filling in the missing values with 0 (wards with no facilities) and convert to integer
wards_final["facility_count"] = wards_final["facility_count"].fillna(0).astype(int)

# 8. Printing the results
print("\n--- Facilities per Ward ---")
print(wards_final[["ward_name", "facility_count"]])

# 9. Verifying the total count
total_counted = wards_final["facility_count"].sum()
print(f"\nTotal counted: {total_counted} of {len(facilities)}")
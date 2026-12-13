import geopandas as gpd
import numpy as np
import rasterio
from rasterio.mask import mask

# 1. Opening the DEM
with rasterio.open("data/raw/dem.tif") as src:
    
    # 2. Loading the wards and REPROJECTing them to the raster's CRS
    # (The DEM is in EPSG:32631, but the wards are in EPSG:4326)
    wards = gpd.read_file("data/processed/wards.gpkg", layer="wards").to_crs(src.crs)
    
    means = []
    
    # 3. Looping through each ward polygon
    for geom in wards.geometry:
        # Masking the DEM to the shape of the ward
        # filled=False tells it to ignore pixels outside the ward
        cells, _ = mask(src, [geom], crop=True, filled=False)
        
        # 4. Calculating the mean of the valid cells and append it
        means.append(float(cells.mean()))

# 5. Adding the results back to the wards dataframe
wards["mean_elevation_m"] = np.round(means, 1)

# 6. Printing the results
print("--- Mean Elevation per Ward ---")
print(wards[["ward_name", "mean_elevation_m"]])
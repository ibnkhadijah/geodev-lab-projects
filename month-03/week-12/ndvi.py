import numpy as np
import rasterio

folder = "data/raw/landsat/"
scene = "LC09_L2SP_191055_20260115_20260117_02_T1"

# 1. Loading the Red band (Band 4)
with rasterio.open(folder + scene + "_SR_B4.TIF") as src:
    red_raw = src.read(1).astype("float32")
    profile = src.profile # Save the metadata for later

# 2. Loading the Near-Infrared band (Band 5)
with rasterio.open(folder + scene + "_SR_B5.TIF") as src:
    nir_raw = src.read(1).astype("float32")

# 3. Finding valid pixels (ignore nodata or 0)
valid = (red_raw > 0) & (nir_raw > 0)

# 4. Applying the USGS scaling factor
red = red_raw * 0.0000275 - 0.2
nir = nir_raw * 0.0000275 - 0.2

# 5. Creating an empty array filled with -9999 (our nodata value)
ndvi = np.full(red.shape, -9999, dtype="float32")

# 6. Calculating the NDVI, making sure we don't divide by zero
total = nir + red
ok = valid & (total != 0)
ndvi[ok] = (nir[ok] - red[ok]) / total[ok]

# 7. Printing the range and mean
low = round(float(ndvi[ok].min()), 3)
high = round(float(ndvi[ok].max()), 3)
print("NDVI range:", low, "to", high)
print("Mean NDVI:", round(float(ndvi[ok].mean()), 3))

# 8. Saving the new NDVI raster
profile.update(dtype="float32", nodata=-9999, count=1)
with rasterio.open("data/processed/ndvi.tif", "w", **profile) as dst:
    dst.write(ndvi, 1)
print("Saved data/processed/ndvi.tif")
import rasterio

# 1. Opening the DEM raster
with rasterio.open("data/raw/dem.tif") as src:
    print("--- RASTER INFO ---")
    print("Width x Height:", src.width, "x", src.height)
    print("Number of Bands:", src.count)
    print("Data Type:", src.dtypes)
    print("CRS:", src.crs)
    print("Pixel Size (Resolution):", src.res)
    print("Nodata Value:", src.nodata)

# 2. Reading the actual pixel values
with rasterio.open("data/raw/dem.tif") as src:
    # Reading the first band (bands start at 1, not 0)
    elevation = src.read(1)
    
    print("\n--- ELEVATION VALUES ---")
    print("Array Shape:", elevation.shape) # (rows, columns)
    print("Smallest Value:", elevation.min()) # You will see the Nodata trap here
    
    # 3. Reading it correctly, masking out the nodata
    elevation_masked = src.read(1, masked=True)
    print("\n--- MASKED ELEVATION VALUES ---")
    print("Smallest Real Value:", round(float(elevation_masked.min()), 1))
    print("Largest Real Value:", round(float(elevation_masked.max()), 1))
    print("Mean Elevation:", round(float(elevation_masked.mean()), 1))
    print("Number of Nodata Cells:", int(elevation_masked.mask.sum()))
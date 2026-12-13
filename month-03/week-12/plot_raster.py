import matplotlib.pyplot as plt
import rasterio

# 1. Opening the NDVI raster we just made
with rasterio.open("data/processed/ndvi.tif") as src:
    # Read the first band and mask out the -9999 background
    ndvi = src.read(1, masked=True)

# 2. Setting up the plot
fig, ax = plt.subplots(figsize=(7, 8))

# 3. Drawing the image
# cmap="RdYlGn" creates a Red-Yellow-Green color ramp (perfect for vegetation)
image = ax.imshow(ndvi, cmap="RdYlGn", vmin=-0.2, vmax=0.9)

# 4. Adding the color bar and title
fig.colorbar(image, ax=ax, label="NDVI")
ax.set_title("Vegetation Index (NDVI) - Ibadan North")

# 5. Removing the axis ticks
ax.set_axis_off()

# 6. Saving the image
fig.savefig("month-03/week-12/ndvi_map.png", dpi=150, bbox_inches="tight")
print("Saved month-03/week-12/ndvi_map.png")
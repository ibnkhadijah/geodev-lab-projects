# Week 12: Raster Data, NDVI, and Zonal Statistics

## What this folder contains
- `inspect_raster.py`: Reads the DEM and shows the "nodata trap".
- `zonal_stats.py`: Calculates the mean elevation for each ward polygon.
- `ndvi.py`: Calculates the Normalized Difference Vegetation Index from Landsat bands.
- `plot_raster.py`: Saves a color-mapped image of the NDVI raster.
- `ndvi_map.png`: The generated NDVI map.

## How i ran it
From the repository root:
`uv run month-03/week-12/plot_raster.py`

## What I found
The mean elevation is about 228 meters, with higher wards in the north. The NDVI map shows healthy vegetation (mean 0.533), but there are clear red patches indicating bare ground or built-up urban areas.

## What went wrong and how I fixed it
When reading the DEM, the minimum value was `-9999`. I fixed this by adding `masked=True` to `src.read()`, which told rasterio to ignore the nodata cells instead of treating them as real elevations.
# Week 11: Coordinate reference systems and spatial operations

## What this folder contains
- `area_wrong_and_right.py`: shows why measuring area in degrees is wrong, and proves the correct area in km2 using UTM 31N.
- `spatial_ops.py`: buffers facilities by 2km and counts how many facilities fall within each ward using a spatial join.
- `coverage_gap.py`: calculates the percentage of each ward that is more than 2km away from the nearest health facility.

## How to run it
From the repository root:
`uv run month-03/week-11/coverage_gap.py`

## What I found
Wards in the center (Agodi, Bodija, Sabo) have 100% coverage, with 0% of their area beyond 2km from a facility. However, outer wards like Samonda and Agbowo have 100% of their area beyond 2km, indicating a severe coverage gap.

## What went wrong and how I fixed it
When trying to run the spatial join, I got a `DataSourceError` because `facilities.gpkg` didn't exist yet. I fixed it by loading the raw `health_facilities.csv`, converting it to a GeoDataFrame using `gpd.points_from_xy()`, and saving it as a `.gpkg` before running the join.
# Month 3: Geospatial Python and Automation

## The Question
Which wards in Ibadan North are furthest from a health facility, and how many people live there?

## What the pipeline does
It takes raw spatial inputs, reprojects them, calculates 6 different indicators (area, facility count, nearest distance, % beyond 2km, mean elevation, and mean NDVI), joins population data, performs data quality checks, and outputs a map, a GeoPackage, and a CSV.

## How i ran it
From the repository root:
`uv run month-03/week-14/pipeline.py`

## Inputs
- Wards layer (`data/processed/wards.gpkg`)
- Facilities layer (`data/processed/facilities.gpkg`)
- Population table (`data/raw/ward_population.csv`)
- DEM (`data/raw/dem.tif`)
- NDVI (`data/processed/ndvi.tif`)

## Outputs
- `ward_indicators.gpkg`
- `ward_indicators.csv`
- `facility_reach_map.png`
- `pipeline.log`

## Findings
Samonda and Agbowo have 100% of their area beyond 2km of a health facility. Despite this lack of access, Agbowo has the highest population in the LGA (52,300 people), and Samonda has 41,200. This indicates a severe healthcare coverage gap for a large population.

## Limitations
The 2km buffer uses straight-line distance (Euclidean). It does not account for actual road networks, travel time, or physical barriers like rivers and walls. 

## Links to each week
- [Week 10: GeoPandas](week-10/README.md)
- [Week 11: CRS & Spatial Ops](week-11/README.md)
- [Week 12: Rasters & NDVI](week-12/README.md)
- [Week 13: Batch Processing](week-13/README.md)
- [Week 14: Pipeline](week-14/README.md)
# Week 14: Analysis Pipeline

## The Question
Which wards in Ibadan North are furthest from a health facility, and how many people live there?

## How i ran it
From the repository root:
`uv run month-03/week-14/pipeline.py`

## What this folder contains
- `ward_tools.py`: The toolbox containing all reusable functions.
- `pipeline.py`: The recipe that runs the 5 stages.
- `outputs/`: The generated GeoPackage, CSV, map, and log file.

## Findings
Samonda and Agbowo have 100% of their area beyond 2km of a health facility. Despite this lack of access, Agbowo has the highest population in the LGA (52,300 people), and Samonda has 41,200. 

## Limitations
The 2km buffer is a straight-line distance (as the crow flies). It does not account for actual road networks or physical barriers like rivers or walls.

## Reflection
This month I learned how to move from clicking in QGIS to writing reproducible Python scripts. The most important lesson was learning how to handle Coordinate Reference Systems (CRS) and reprojecting data before measuring it.
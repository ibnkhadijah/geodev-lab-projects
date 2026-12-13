import logging
import time
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import geopandas as gpd

# Importing your custom toolbox
import ward_tools as wt

# --- SETTINGS ---
WARDS = Path("data/processed/wards.gpkg")
WARDS_LAYER = "wards"
FACILITIES = Path("data/processed/facilities.gpkg")
FACILITIES_LAYER = "facilities"
POPULATION_CSV = Path("data/raw/ward_population.csv")
DEM = Path("data/raw/dem.tif")
NDVI = Path("data/processed/ndvi.tif")
WORKING_CRS = "EPSG:32631"
REACH_M = 2000
OUT_DIR = Path("month-03/week-14/outputs")
# ----------------

OUT_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(OUT_DIR / "pipeline.log", mode="w"),
        logging.StreamHandler()
    ]
)
log = logging.getLogger("pipeline")

def load():
    """Read every input and report how many rows each one has."""
    wards = wt.load_layer(WARDS, WARDS_LAYER)
    facilities = wt.load_layer(FACILITIES, FACILITIES_LAYER)
    population = pd.read_csv(POPULATION_CSV)
    log.info(f"Loaded {len(wards)} wards, {len(facilities)} facilities, {len(population)} population rows")
    return wards, facilities, population

def prepare(wards, facilities):
    """Put both vector layers in the working CRS with valid geometry."""
    wards = wt.prepare(wards, WORKING_CRS)
    facilities = wt.prepare(facilities, WORKING_CRS)
    log.info(f"Reprojected everything to {WORKING_CRS}")
    return wards, facilities

def analyse(wards, facilities, population):
    """Add one indicator column at a time, then join the population table."""
    wards["area_km2"] = (wards.area / 1_000_000).round(2)
    wards = wt.count_points(wards, facilities, "ward_name", "facilities")
    wards = wt.nearest_distance_km(wards, facilities, "nearest_km")
    wards = wt.percent_beyond(wards, facilities, REACH_M, "pct_beyond_2km")
    wards = wt.zonal_mean(wards, DEM, "mean_elev_m", decimals=1)
    wards = wt.zonal_mean(wards, NDVI, "mean_ndvi", decimals=3)
    
    # Clean names and join population
    wards["join_key"] = wards["ward_name"].apply(wt.clean_name)
    population["join_key"] = population["ward"].apply(wt.clean_name)
    wards = wards.merge(population[["join_key", "population_2024"]], on="join_key", how="left")
    
    matched = wards["population_2024"].notna().sum()
    if matched < len(wards):
        log.warning(f"Population matched only {matched} of {len(wards)} wards")
    
    wards = wards.drop(columns=["join_key"])
    log.info("Analysis complete")
    return wards

def check(wards, facilities):
    """Test results against things that must be true, and warn if not."""
    counted = wards["facilities"].sum()
    if counted != len(facilities):
        outside = len(facilities) - counted
        log.warning(f"{outside} facilities fall outside every ward")
    else:
        log.info(f"Check passed: all {counted} facilities counted once")
    
    pct = wards["pct_beyond_2km"]
    if (pct < 0).any() | (pct > 100).any():
        log.warning("Some percentages are outside 0 to 100")
    else:
        log.info("Check passed: every percentage is between 0 and 100")

def export(wards, facilities):
    """Write the dataset, a table and a map into the outputs folder."""
    wards.to_file(OUT_DIR / "ward_indicators.gpkg", layer="ward_indicators", driver="GPKG")
    
    table = wards.drop(columns="geometry")
    table.to_csv(OUT_DIR / "ward_indicators.csv", index=False)
    
    fig, ax = plt.subplots(figsize=(7, 8))
    wards.plot(ax=ax, column="pct_beyond_2km", cmap="YlOrRd", legend=True, edgecolor="#037E8E", legend_kwds={"label": "% of ward beyond 2 km"})
    facilities.plot(ax=ax, color="#0B1F33", markersize=10)
    ax.set_title("Health facility reach by ward")
    ax.set_axis_off()
    fig.savefig(OUT_DIR / "facility_reach_map.png", dpi=150, bbox_inches="tight")
    log.info(f"Wrote outputs to {OUT_DIR}")

def main():
    """Run the five stages in order."""
    start = time.perf_counter()
    wards, facilities, population = load()
    wards, facilities = prepare(wards, facilities)
    wards = analyse(wards, facilities, population)
    check(wards, facilities)
    export(wards, facilities)
    log.info(f"Pipeline finished in {time.perf_counter() - start:.1f} seconds")

if __name__ == "__main__":
    main()
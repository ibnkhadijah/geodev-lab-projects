import geopandas as gpd
import pandas as pd
import glob
import os
import logging
from pathlib import Path

# --- SETUP LOGGING ---
# This will print to the screen AND save a log file
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("month-03/week-13/batch_run.log", mode="w"),
        logging.StreamHandler()
    ]
)
log = logging.getLogger("batch")

# --- SETUP PATHS ---
# Finding all CSV files in the lga_facilities folder
folder_path = "data/raw/lga_facilities/"
csv_files = glob.glob(os.path.join(folder_path, "*.csv"))

# Creating all the output folder if it doesn't exist
out_dir = Path("data/processed/lga_points")
out_dir.mkdir(parents=True, exist_ok=True)

log.info(f"Found {len(csv_files)} files to process.")

# --- THE BATCH LOOP ---
for file_path in csv_files:
    # Geting just the filename (e.g., 'ibadan_north.csv')
    filename = os.path.basename(file_path)
    # Remove the '.csv' to make the layer name (e.g., 'ibadan_north')
    layer_name = os.path.splitext(filename)[0]
    
    try:
        # 1. Reading the CSV
        df = pd.read_csv(file_path)
        
        # 2. Checking if the required columns exist
        if "longitude" not in df.columns or "latitude" not in df.columns:
            raise ValueError("Missing longitude or latitude columns")
            
        # 3. Converting to GeoDataFrame
        gdf = gpd.GeoDataFrame(
            df, 
            geometry=gpd.points_from_xy(df["longitude"], df["latitude"]),
            crs="EPSG:4326"
        )
        
        # 4. Saving it to GeoPackage
        out_file = out_dir / f"{layer_name}.gpkg"
        gdf.to_file(out_file, layer=layer_name, driver="GPKG")
        
        log.info(f"Successfully processed {filename} -> {out_file}")
        
    except Exception as e:
        # If ANYTHING goes wrong with this file, log the error and move to the next file
        log.error(f"FAILED to process {filename}: {e}")

log.info("Batch processing complete!")
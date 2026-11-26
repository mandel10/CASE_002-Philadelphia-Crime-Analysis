import pandas as pd
import folium
import os

# ============================================================
# CASE 002 - GEOGRAPHIC ANALYSIS
# ============================================================

csv_file = r"C:\Users\HP\Desktop\INVESTIGATIVE_ANALYST\03_PROJECTS\CASE_002\04_ANALYSIS\cleaned_crime_2025.csv"

output_folder = r"C:\Users\HP\Desktop\INVESTIGATIVE_ANALYST\03_PROJECTS\CASE_002\05_VISUALS"

df = pd.read_csv(csv_file)

# Keep records with coordinates
geo_df = df.dropna(subset=["lat", "lng"]).copy()

# Philadelphia approximate center
center_lat = geo_df["lat"].mean()
center_lng = geo_df["lng"].mean()

crime_map = folium.Map(
    location=[center_lat, center_lng],
    zoom_start=11
)

# Sample records so the map remains manageable
sample = geo_df.sample(
    min(5000, len(geo_df)),
    random_state=42
)

for _, row in sample.iterrows():

    folium.CircleMarker(
        location=[
            row["lat"],
            row["lng"]
        ],
        radius=2,
        popup=(
            f"Incident: {row['text_general_code']}<br>"
            f"District: {row['dc_dist']}<br>"
            f"Date: {row['dispatch_date']}<br>"
            f"Hour: {row['hour']}"
        ),
        fill=True
    ).add_to(crime_map)

output_file = os.path.join(
    output_folder,
    "crime_incident_map.html"
)

crime_map.save(output_file)

print("Crime map created:")
print(output_file)
# ============================================================
# 23. GEOGRAPHIC CONCENTRATION
# ============================================================

geo_summary = (
    df.dropna(subset=["lat", "lng"])
      .groupby(["location_block", "lat", "lng"])
      .size()
      .reset_index(name="incident_count")
      .sort_values(
          "incident_count",
          ascending=False
      )
      .head(50)
)

geo_summary.to_csv(
    os.path.join(
        output_folder,
        "top_geographic_locations.csv"
    ),
    index=False
)

print("\nTOP GEOGRAPHIC LOCATIONS:")
print(geo_summary.head(20))
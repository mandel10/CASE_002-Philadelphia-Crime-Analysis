import pandas as pd
import os

# ============================================================
# CASE 002 - PHILADELPHIA CRIME INCIDENT ANALYSIS
# ============================================================

# File paths
csv_file = r"C:\Users\HP\Desktop\INVESTIGATIVE_ANALYST\03_PROJECTS\CASE_002\01_DATA\crime_incidents_2025.csv.csv"

output_folder = r"C:\Users\HP\Desktop\INVESTIGATIVE_ANALYST\03_PROJECTS\CASE_002\04_ANALYSIS"

# Create output folder if it does not exist
os.makedirs(output_folder, exist_ok=True)

# ============================================================
# 1. LOAD DATA
# ============================================================

df = pd.read_csv(csv_file)

# Fix the first column name
df.rename(
    columns={
        df.columns[0]: "the_geom"
    },
    inplace=True
)

print("Original dataset shape:")
print(df.shape)

# ============================================================
# 2. REMOVE COMPLETELY EMPTY COLUMN
# ============================================================

df.drop(columns=["gdb_geomattr_data"], inplace=True)

print("\nAfter removing empty column:")
print(df.shape)

# ============================================================
# 3. CHECK DUPLICATES
# ============================================================

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nDuplicate Object IDs:")
print(df["objectid"].duplicated().sum())

# ============================================================
# 4. CONVERT DATE
# ============================================================

df["dispatch_date"] = pd.to_datetime(
    df["dispatch_date"],
    errors="coerce"
)

# ============================================================
# 5. CREATE MONTH
# ============================================================

df["month"] = df["dispatch_date"].dt.month

# ============================================================
# 6. CREATE DAY OF WEEK
# ============================================================

df["day_of_week"] = df["dispatch_date"].dt.day_name()

# ============================================================
# 7. CREATE TIME PERIOD
# ============================================================

def time_period(hour):

    if 0 <= hour < 6:
        return "Late Night"

    elif 6 <= hour < 12:
        return "Morning"

    elif 12 <= hour < 18:
        return "Afternoon"

    elif 18 <= hour < 24:
        return "Evening"

    else:
        return "Unknown"


df["time_period"] = df["hour"].apply(time_period)

# ============================================================
# 8. BASIC DATA PROFILE
# ============================================================

print("\nDATASET SHAPE:")
print(df.shape)

print("\nMISSING VALUES:")
print(df.isnull().sum().sort_values(ascending=False))

print("\nTOP INCIDENT TYPES:")
print(
    df["text_general_code"]
    .value_counts()
    .head(15)
)

print("\nINCIDENTS BY DISTRICT:")
print(
    df["dc_dist"]
    .value_counts()
    .sort_index()
)

print("\nINCIDENTS BY TIME PERIOD:")
print(
    df["time_period"]
    .value_counts()
)

print("\nINCIDENTS BY DAY:")
print(
    df["day_of_week"]
    .value_counts()
)

# ============================================================
# 9. SAVE CLEANED DATA
# ============================================================

cleaned_file = os.path.join(
    output_folder,
    "cleaned_crime_2025.csv"
)

df.to_csv(
    cleaned_file,
    index=False
)

print("\nCleaned dataset saved to:")
print(cleaned_file)
# ============================================================
# 10. TOP INCIDENT TYPES BY DISTRICT
# ============================================================

district_crime = (
    df.groupby(["dc_dist", "text_general_code"])
      .size()
      .reset_index(name="incident_count")
      .sort_values(
          ["dc_dist", "incident_count"],
          ascending=[True, False]
      )
)

print("\nTOP INCIDENT TYPES BY DISTRICT:")
print(district_crime.head(30))


# ============================================================
# 11. INCIDENTS BY HOUR
# ============================================================

hourly_incidents = (
    df.groupby("hour")
      .size()
      .reset_index(name="incident_count")
      .sort_values("hour")
)

print("\nINCIDENTS BY HOUR:")
print(hourly_incidents)


# ============================================================
# 12. INCIDENT TYPE BY TIME PERIOD
# ============================================================

crime_time = (
    df.groupby(["time_period", "text_general_code"])
      .size()
      .reset_index(name="incident_count")
      .sort_values("incident_count", ascending=False)
)

print("\nTOP INCIDENT TYPES BY TIME PERIOD:")
print(crime_time.head(30))


# ============================================================
# 13. INCIDENTS BY MONTH
# ============================================================

monthly_incidents = (
    df.groupby("month")
      .size()
      .reset_index(name="incident_count")
      .sort_values("month")
)

print("\nINCIDENTS BY MONTH:")
print(monthly_incidents)


# ============================================================
# 14. INCIDENTS BY DAY OF WEEK
# ============================================================

day_incidents = (
    df.groupby("day_of_week")
      .size()
      .reset_index(name="incident_count")
)

day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

day_incidents["day_of_week"] = pd.Categorical(
    day_incidents["day_of_week"],
    categories=day_order,
    ordered=True
)

day_incidents = day_incidents.sort_values("day_of_week")

print("\nINCIDENTS BY DAY:")
print(day_incidents)


# ============================================================
# 15. TOP LOCATIONS
# ============================================================

top_locations = (
    df.groupby("location_block")
      .size()
      .reset_index(name="incident_count")
      .sort_values("incident_count", ascending=False)
      .head(20)
)

print("\nTOP 20 LOCATIONS BY INCIDENT COUNT:")
print(top_locations)


# ============================================================
# 16. SAVE ANALYSIS TABLES
# ============================================================

district_crime.to_csv(
    os.path.join(output_folder, "district_crime.csv"),
    index=False
)

hourly_incidents.to_csv(
    os.path.join(output_folder, "hourly_incidents.csv"),
    index=False
)

crime_time.to_csv(
    os.path.join(output_folder, "crime_time_period.csv"),
    index=False
)

monthly_incidents.to_csv(
    os.path.join(output_folder, "monthly_incidents.csv"),
    index=False
)

day_incidents.to_csv(
    os.path.join(output_folder, "day_incidents.csv"),
    index=False
)

top_locations.to_csv(
    os.path.join(output_folder, "top_locations.csv"),
    index=False
)

print("\nAnalysis tables saved successfully.")
# ============================================================
# 17. DEEP INVESTIGATION - PEAK HOUR
# ============================================================

peak_hour = (
    df[df["hour"] == 16]
    ["text_general_code"]
    .value_counts()
    .head(15)
)

print("\nINCIDENT TYPES AT 4 PM:")
print(peak_hour)


# ============================================================
# 18. DEEP INVESTIGATION - TOP LOCATION
# ============================================================

top_location = "5500 BLOCK TULIP ST"

location_analysis = (
    df[df["location_block"] == top_location]
    ["text_general_code"]
    .value_counts()
    .head(15)
)

print("\nINCIDENT TYPES AT TOP LOCATION:")
print(location_analysis)


# ============================================================
# 19. TOP LOCATION BY HOUR
# ============================================================

location_hour = (
    df[df["location_block"] == top_location]
    .groupby("hour")
    .size()
    .reset_index(name="incident_count")
    .sort_values("incident_count", ascending=False)
)

print("\nTOP LOCATION BY HOUR:")
print(location_hour)


# ============================================================
# 20. LOCATION + INCIDENT TYPE
# ============================================================

location_crime = (
    df.groupby(
        ["location_block", "text_general_code"]
    )
    .size()
    .reset_index(name="incident_count")
    .sort_values(
        "incident_count",
        ascending=False
    )
    .head(30)
)

print("\nTOP LOCATION + INCIDENT TYPE COMBINATIONS:")
print(location_crime)


# ============================================================
# 21. SAVE DEEP INVESTIGATION RESULTS
# ============================================================

peak_hour.to_csv(
    os.path.join(
        output_folder,
        "peak_hour_incident_types.csv"
    )
)

location_analysis.to_csv(
    os.path.join(
        output_folder,
        "top_location_incident_types.csv"
    )
)

location_hour.to_csv(
    os.path.join(
        output_folder,
        "top_location_by_hour.csv"
    ),
    index=False
)

location_crime.to_csv(
    os.path.join(
        output_folder,
        "location_incident_type_combinations.csv"
    ),
    index=False
)

print("\nDeep investigation results saved.")
# ============================================================
# 22. DISTRICT CRIME COMPOSITION
# ============================================================

district_totals = (
    df.groupby("dc_dist")
      .size()
      .reset_index(name="district_total")
)

district_crime_pct = (
    df.groupby(["dc_dist", "text_general_code"])
      .size()
      .reset_index(name="incident_count")
)

district_crime_pct = district_crime_pct.merge(
    district_totals,
    on="dc_dist"
)

district_crime_pct["percentage"] = (
    district_crime_pct["incident_count"]
    / district_crime_pct["district_total"]
    * 100
)

district_crime_pct = district_crime_pct.sort_values(
    "percentage",
    ascending=False
)

print("\nDISTRICT CRIME COMPOSITION:")
print(district_crime_pct.head(30))

district_crime_pct.to_csv(
    os.path.join(
        output_folder,
        "district_crime_composition.csv"
    ),
    index=False
)
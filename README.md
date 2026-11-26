# CASE 002: Philadelphia Crime Incident Analysis (2025)

**Investigative Analytics | Python | SQL | Power BI**

## Project Overview

What can recorded crime incident data reveal about patterns across time, location, and incident categories?

For this project, I analyzed **152,555 recorded crime incidents in Philadelphia during 2025** to identify patterns, examine incident distribution, and explore areas that may warrant further investigation.

Inspired by investigative analytics and the use of data to support decision-making, this project demonstrates how raw public data can be transformed into meaningful analytical insights.

## Project Objectives

The investigation focused on answering seven questions:

1. Which incident categories were recorded most frequently?
2. At what times were incidents most frequently recorded?
3. Which days of the week had the highest incident volumes?
4. Which months recorded the highest incident volumes?
5. How did recorded incidents vary across police districts?
6. Which locations had the highest recorded incident counts?
7. What patterns could be identified for further investigation?

## Dataset

- **Location:** Philadelphia, Pennsylvania, USA
- **Period:** January–December 2025
- **Records:** 152,555
- **Source:** Philadelphia crime incident open data
- **Format:** CSV

The dataset included incident dates, times, categories, police districts, location descriptions, and geographic coordinates.

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Data cleaning and exploration |
| Pandas | Data manipulation and analysis |
| SQLite | SQL queries and aggregation |
| Power BI | Interactive dashboard development |
| CSV | Data storage and exchange |

## Analytical Workflow

### 1. Data Cleaning — Python

Used Python and Pandas to:

- Inspect the dataset structure.
- Identify missing values.
- Remove an entirely empty column.
- Check for duplicate records.
- Examine missing geographic coordinates.
- Create additional analytical fields:
  - Month
  - Day of week
  - Time period
- Export the cleaned dataset.

**Result:** A cleaned dataset containing 152,555 records and 21 columns.

### 2. Data Investigation — SQL

Used SQLite to query and examine the incident records.

The investigation focused on:

- Counting recorded incidents.
- Grouping incidents by category.
- Comparing incident volumes.
- Examining hourly and location-based patterns.
- Aggregating records for further analysis.

### 3. Data Visualization — Power BI

Developed an interactive dashboard to explore the findings.

The dashboard includes:

- Total recorded incidents.
- Number of incident categories.
- Number of police districts.
- Number of recorded locations.
- Top 10 incident categories.
- Incidents by hour.
- Incidents by day of the week.
- Monthly incident distribution.
- Incidents by time period.
- Geographic distribution of incidents.
- Incident counts by police district.
- Top 10 recorded locations.

## Key Findings

### Incident Categories

Thefts were the most frequently recorded incident category, with **36,888 incidents**.

Other frequently recorded categories included:

| Incident Category | Recorded Incidents |
|---|---:|
| Thefts | 36,888 |
| Other Assaults | 26,642 |
| All Other Offenses | 16,449 |
| Motor Vehicle Theft | 14,592 |
| Vandalism/Criminal Mischief | 12,656 |
| Theft from Vehicle | 9,771 |
| Fraud | 8,933 |

### Time of Day

Afternoon recorded the highest incident volume.

| Time Period | Incidents |
|---|---:|
| Afternoon | 55,717 |
| Morning | 43,156 |
| Evening | 37,510 |
| Late Night | 16,172 |

The highest individual hourly count occurred at **4 PM (16:00)**, with 11,334 recorded incidents.

### Day of the Week

Tuesday recorded the highest number of incidents at **24,426**.

Sunday recorded the lowest, at 18,150.

### Monthly Distribution

July recorded the highest monthly incident volume, with **14,438 incidents**.

February recorded the lowest, with 10,492 incidents.

### Police Districts

District 9 recorded the highest incident count, with **13,248 incidents**.

Other districts with high recorded counts included:

- District 15 — 12,158
- District 22 — 11,009
- District 24 — 10,925
- District 25 — 10,080

### Location Analysis

The location with the highest recorded incident count was:

**5500 BLOCK TULIP ST — 546 incidents**

Other frequently recorded locations included:

- 3900 BLOCK ARAMINGO AVE
- 2100 BLOCK SOUTH ST
- 1500 BLOCK SPRUCE ST
- 7900 BLOCK E ROOSEVELT BLV

## Dashboard Preview

### Overview Dashboard

![CASE 002 Overview Dashboard](05_VISUALS/dashboard_overview.png)

### Location and District Dashboard

![CASE 002 Location and District Dashboard](05_VISUALS/dashboard_location_district.png)

*Add your exported Power BI dashboard screenshots to the `05_VISUALS` folder using the filenames shown above.*

## Investigative Interpretation

The analysis revealed differences in recorded incident volumes across categories, time periods, police districts, and locations.

Afternoon hours showed the highest recorded incident volume, while certain locations and districts accounted for more records than others.

These observations provide starting points for further investigation.

However, the analysis does not establish why these patterns occurred or prove a relationship between location, time, and criminal activity.

## Limitations

Several limitations should be considered:

- Incident counts are not the same as crime rates.
- Population differences between districts were not included.
- Some records lacked geographic coordinates.
- Reporting behavior and policing activity may influence recorded incident volumes.
- The analysis does not establish causation.
- The dataset may not represent all criminal activity.

Therefore, locations with higher recorded incident counts should not automatically be classified as more dangerous.

## Project Structure

```text
CASE_002/
│
├── 01_DATA/
│   └── crime_incidents_2025.csv.csv
│
├── 02_SQL/
│
├── 03_PYTHON/
│   └── case_002_analysis.py
│
├── 04_ANALYSIS/
│   ├── cleaned_crime_2025.csv
│   └── analysis_tables/
│
├── 05_VISUALS/
│   ├── dashboard_overview.png
│   └── dashboard_location_district.png
│
├── 06_REPORT/
│   └── CASE_002_REPORT.md
│
├── CASE_002_Investigative_Dashboard.pbix
└── README.md
```

## Key Learning Outcomes

Through this project, I strengthened my ability to:

- Clean and prepare large datasets using Python.
- Investigate data using SQL.
- Identify patterns across multiple dimensions.
- Build interactive dashboards in Power BI.
- Communicate findings through data storytelling.
- Recognize analytical limitations and avoid unsupported conclusions.

## Conclusion

CASE_002 demonstrates a complete analytical workflow, from raw public data to an interactive investigative dashboard.

The most important lesson was that **identifying a pattern is only the beginning of an investigation.**

An analyst must also understand what the data can support, what it cannot explain, and what questions should come next.

---

**Project:** CASE_002 — Philadelphia Crime Incident Analysis  
**Focus:** Investigative Analytics  
**Tools:** Python | Pandas | SQLite | Power BI  
**Status:** Completed

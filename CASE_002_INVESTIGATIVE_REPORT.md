# CASE 002 — Philadelphia Crime Incident Analysis

## 1. Project Objective

The objective of this investigation was to analyze Philadelphia crime incident data from 2025 and identify patterns across incident type, time, day, police district, and location.

The project used Python and SQL to clean, analyze, and investigate the dataset.

---

## 2. Dataset

The dataset contained 152,555 crime incidents.

The analysis included information about:

- Incident type
- Police district
- Date
- Time
- Location block
- Latitude
- Longitude

---

## 3. Data Quality

The dataset contained:

- 152,555 records
- 0 duplicate rows
- 0 duplicate Object IDs

One completely empty field, `gdb_geomattr_data`, was removed.

Some records were missing geographic coordinates, so location-based analysis should be interpreted with that limitation in mind.

---

## 4. Key Findings

### Incident Types

The most frequently recorded incident category was Thefts, with 36,888 incidents.

Other frequently recorded categories included:

- Other Assaults
- All Other Offenses
- Motor Vehicle Theft
- Vandalism/Criminal Mischief
- Theft from Vehicle
- Fraud

---

### Time

The afternoon contained the highest number of incidents among the four broad time periods.

The highest single hour was 4 PM, with 11,334 incidents.

5 PM followed with 10,699 incidents.

---

### Monthly Pattern

July recorded the highest number of incidents, with 14,438.

March recorded the lowest, with 10,438.

---

### Day of Week

Tuesday recorded the highest number of incidents, with 24,426.

Sunday recorded the lowest, with 18,150.

---

### Police Districts

District 9 recorded the highest number of incidents, with 13,248.

District 15 followed with 12,158.

District 22 recorded 11,009 incidents.

These figures represent incident counts and should not be interpreted as crime rates or measures of danger.

---

### Location

The 5500 BLOCK TULIP ST recorded the highest number of incidents among the location blocks, with 546 incidents.

Other frequently occurring locations included:

- 3900 BLOCK ARAMINGO AVE
- 2100 BLOCK SOUTH ST
- 1500 BLOCK SPRUCE ST

Repeated incident counts at a location indicate an area for further investigation but do not by themselves establish a cause or criminal connection.

---

## 5. Investigative Questions

The analysis raises several questions for further investigation:

1. Why do incident counts peak around 4 PM?
2. Which incident categories contribute most to the afternoon peak?
3. Are certain incident types concentrated in particular districts?
4. Do repeated locations show consistent incident types?
5. Are specific locations associated with particular time periods?
6. Are there geographic clusters that warrant further spatial analysis?

---

## 6. Limitations

Incident counts do not represent crime rates.

The dataset may be affected by differences in reporting, population, activity levels, and other factors.

Missing geographic coordinates also limit some location-based analysis.

The patterns identified in this project describe the dataset and do not establish causation.

---

## 7. Tools

- Python
- Pandas
- Matplotlib
- Seaborn
- SQLite
- SQL
- VS Code

---

## 8. Next Investigation

The next phase will investigate relationships between location, time, and incident type and use geographic analysis to identify spatial patterns.
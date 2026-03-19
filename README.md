# SpaceX Falcon 9 First Stage Landing Prediction

## Overview

SpaceX advertises Falcon 9 rocket launches at a cost of $62 million, significantly below the industry average of $165 million. A large part of this saving comes from the reuse of the Falcon 9 first stage booster. Being able to predict whether the first stage will land successfully allows us to estimate the true cost of a launch — information that could be valuable for any company competing against SpaceX in the commercial launch market.

This project applies the full data science workflow: data collection, wrangling, exploratory analysis, interactive visualization, and machine learning classification to predict landing outcomes.

---

## Project Structure

```
applied-data-science-capstone/
├── Datasets/
│   ├── dataset_part1.csv          # API-collected launch data
│   ├── dataset_part2.csv          # Scraped launch data (Wikipedia)
│   ├── dataset_part3.csv          # Feature matrix (one-hot encoded)
│   └── spacex_launch_dash.csv     # Dataset for the Dash dashboard
├── notebooks/
│   ├── 01_data_collection_api.ipynb
│   ├── 02_data_collection_scraping.ipynb
│   ├── 03_data_wrangling.ipynb
│   ├── 04_sql_analysis.ipynb
│   ├── 05_eda_visualization_features.ipynb
│   ├── 06_folium_map.ipynb
│   └── 08_ml_prediction.ipynb
└── dash_app/
    └── spacex_dash_app.py
```

---

## Notebooks

### 01: Data Collection via API
Queries the SpaceX REST API v4 to retrieve historical launch records. Resolves nested IDs (rockets, launchpads, payloads, cores) through secondary API endpoints to produce a structured dataset.

### 02: Data Collection via Web Scraping
Scrapes the Wikipedia page listing all Falcon 9 and Falcon Heavy launches using BeautifulSoup. Extracts flight number, date, booster version, launch site, payload, orbit, and landing outcome from HTML tables.

### 03: Data Wrangling
Performs exploratory data analysis on the collected dataset. Identifies and handles missing values, and creates the binary target variable `Class` (1 = successful landing, 0 = unsuccessful).

### 04: SQL Analysis
Loads the dataset into a local SQLite database and answers 10 analytical questions using SQL queries covering aggregation, filtering, subqueries, and date-based operations.

### 05: EDA with Visualization and Feature Engineering
Produces 6 visualizations exploring relationships between flight number, payload mass, orbit type, launch site, and landing outcome. Applies one-hot encoding to categorical variables and exports the final feature matrix for machine learning.

### 06: Interactive Geospatial Analysis with Folium
Builds interactive maps to visualize launch sites and color-code landing outcomes. Uses the Haversine formula to measure distances from each launch site to nearby infrastructure (coastline, highway, railway, city).

### 08: Machine Learning Classification
Trains and compares four classification models using `GridSearchCV` with 10-fold cross-validation:

| Model | Tuned via |
|-------|-----------|
| Logistic Regression | Regularization strength `C` |
| Support Vector Machine | Kernel, `C`, `gamma` |
| Decision Tree | Depth, criteria, split strategy |
| K-Nearest Neighbors | `n_neighbors`, distance metric |

---

## Interactive Dashboard

The Dash application in `dash_app/spacex_dash_app.py` provides real-time interactive visual analytics:

- **Dropdown** to filter by launch site or view all sites
- **Pie chart** showing success counts per site or success/failure ratio for a selected site
- **Range slider** to filter launches by payload mass (0 to 10,000 kg)
- **Scatter chart** showing payload vs. outcome, color-labeled by booster version



## Requirements

```
pandas
numpy
matplotlib
seaborn
scikit-learn
folium
requests
beautifulsoup4
dash
plotly
sqlite3
```

Install all dependencies:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn folium requests beautifulsoup4 dash plotly
```

---

## Data Sources

- [SpaceX REST API v4](https://github.com/r-spacex/SpaceX-API)
- [Wikipedia — List of Falcon 9 and Falcon Heavy launches](https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches)
- IBM Skills Network static dataset mirrors

---

## Course

IBM Data Science Professional Certificate — Applied Data Science Capstone  
[Coursera](https://www.coursera.org/professional-certificates/ibm-data-science)

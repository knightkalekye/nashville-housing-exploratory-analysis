# Nashville Housing Exploratory Data Analysis (EDA)

I analyzed **56,532 cleaned Nashville property sales records** by connecting Python (`pandas`, `SQLAlchemy`, `seaborn`, `matplotlib`) directly to my MySQL database (`housing_project`) to uncover pricing trends, seasonal patterns, and data anomalies.

---

## Key Findings & Visualizations

### 1. Bulk Condo Deals & $100 Transfers Skew the Average Price
When comparing the mean and median sale prices, the average price was significantly higher than what a typical home actually costs. Digging into the outliers revealed why:

- **Multi-million-dollar bulk deals:** Several `RESIDENTIAL CONDO` rows had the exact same `$54,278,060` price and missing square footage. Instead of individual condo prices, the county recorded the entire building's bulk purchase price on every single unit.
- **Non-market transfers:** 95 properties sold for under `$10,000`, which typically points to family transfers or quitclaim deeds rather than true market sales.

Because of these extremes, the **median** is a much more accurate way to measure typical home prices in this dataset.

### 2. Yearly Sales Volume vs. Median Price Growth
Tracking transactions over time shows how both buyer demand and median property values shifted year over year.

![Nashville Housing: Sales Volume vs. Median Price by Year](charts/1_yearly_trend.png)

### 3. Strong Spring & Summer Seasonality
Property sales follow a clear seasonal cycle, picking up sharply in the spring and peaking during the summer months before slowing down in late autumn and winter.

![Monthly Seasonality: Total Property Sales by Month](charts/2_monthly_seasonality.png)

### 4. Location Drives Major Price Differences
Comparing cities with at least 50 recorded transactions highlights significant price gaps across the greater Nashville area.

![Median Sale Price by City](charts/3_city_prices.png)

### 5. Construction Era & Property Value
Grouping homes by the era they were built shows how modern builds and historic properties compare in median sale price.

![Median Sale Price by Construction Era](charts/4_construction_era.png)

### 6. Square Footage vs. Sale Price (Core Market)
Filtering out extreme commercial/bulk outliers (focusing on core market sales under $2M and 8,000 sq ft) reveals a clear positive relationship between finished living area and sale price.

![Finished Area vs. Sale Price](charts/5_area_vs_price.png)

---

## Tools & Technologies Used
- **Database:** MySQL (`nashville_staging` cleaned table)
- **Python Libraries:** `pandas`, `SQLAlchemy`, `mysql-connector-python`, `matplotlib`, `seaborn`

## Repository Structure
- `Nashville_analysis.py` – Python script for database connection, outlier detection, summary statistics, and chart generation.
- `charts/` – High-resolution `.png` visualizations exported from the analysis.
- `README.md` – Project overview, methodology, and visual findings.

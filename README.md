# Nashville Housing Exploratory Data Analysis (EDA)

Exploratory data analysis of **56,532 cleaned Nashville property sales records** using **Python (`pandas`, `matplotlib`, `seaborn`, `SQLAlchemy`)** connected directly to a **MySQL** database.

## Key Findings & Insights

### 1. Severe Right-Skewness & Bulk-Sale Anomalies
* **Finding:** While typical residential homes trade in the low-to-mid hundreds of thousands, extreme outliers heavily skew the dataset's average price upward.
* **Anomalies Detected:** 
  * **High-End Bulk Transfers:** Multiple `RESIDENTIAL CONDO` records share an identical **$54,278,060** sale price with missing square footage—representing institutional portfolio/building acquisitions recorded across individual unit parcels.
  * **Low-End Non-Market Transfers:** **95 sales** were recorded below **$10,000**, reflecting family transfers, quitclaim deeds, or partial-interest transfers rather than open-market purchases.
* **Takeaway:** Using the **median** rather than the mean provides a far more accurate benchmark of typical home values in this market.

---

### 2. Steady Multi-Year Appreciation & Partial-Year Reporting Drop
![Yearly Trend](charts/1_yearly_trend.png)
* **Trend:** Median sale prices climbed consistently year over year across the core dataset period, reflecting sustained demand and property appreciation in the Nashville metro area.
* **Data Anomaly Note:** Transaction volume drops sharply in the final recorded year—not due to a market downturn, but because data collection ended mid-year (partial-year coverage).

---

### 3. Strong Spring & Summer Real Estate Seasonality
![Monthly Seasonality](charts/2_monthly_seasonality.png)
* **Pattern:** Property transactions follow a clear seasonal cycle, surging during late spring and summer (**May, June, and July**) and reaching their lowest volume during winter (**January and February**).
* **Takeaway:** Inventory and buyer competition peak in Q2/Q3, whereas winter months offer significantly lower market activity.

---

### 4. Significant Location-Based Price Premiums
![City Prices](charts/3_city_prices.png)
* **Pattern:** Among cities with at least 50 recorded transactions, affluent suburbs like **Brentwood** and **Nashville** command substantially higher median prices than surrounding municipalities such as **Madison**, **Antioch**, and **Goodlettsville**.
* **Takeaway:** Location remains one of the strongest pricing drivers across Davidson County and neighboring areas.

---

### 5. "U-Shaped" Construction Era Value & Square Footage Correlation
![Construction Era](charts/4_construction_era.png)
![Area vs Price](charts/5_area_vs_price.png)
* **Pattern:** Median prices by construction era show a distinct U-shaped curve—**Modern builds (2000+)** and **Historic properties (Pre-1950)** command higher median prices than mid-century homes (1950–1999), driven by modern amenities in new builds and prime central neighborhoods/renovations in historic homes.
* **Size Relationship:** Within the core residential market (under $2M), **Finished Area (sq ft)** shows a strong positive correlation with **Sale Price**, confirming living space as a primary value driver once bulk commercial outliers are separated.

## Tools & Libraries Used
* **Database:** MySQL 8.0 (`housing_project.nashville_staging`)
* **Python Libraries:** `pandas`, `matplotlib`, `seaborn`, `SQLAlchemy`, `mysql-connector-python`

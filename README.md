Nashville Housing Exploratory Data Analysis

I analyzed 56,532 cleaned Nashville property sales records by connecting Python directly to my MySQL database (housing_project) to look for pricing trends, seasonal patterns, and weird data anomalies.

What I Found in the Data

1. Bulk condo deals and $100 transfers skew the average price

When I compared the mean and median sale prices, the average was much higher than what a typical home actually costs. Digging into the outliers showed why:
• Multi-million-dollar bulk deals: Several RESIDENTIAL CONDO rows had the exact same $54,278,060 price and missing square footage. Instead of individual condo prices, the county recorded the entire building's bulk purchase price on every single unit.
• Non-market transfers: 95 properties sold for under $10,000, which usually points to family transfers or quitclaim deeds rather than real market sales.
Because of these extremes, the median is a much better way to measure typical home prices here than the average.

2. Prices grew steadily every year, but 2016 drops off mid-year

Median home prices climbed consistently year over year across the dataset. While the total number of sales looks like it crashes in the final year, checking the dates showed that data collection simply stopped mid-year rather than the market slowing down.

3. Home sales peak in late spring and summer

The Nashville housing market follows a predictable seasonal cycle. Sales pick up in spring, hit their highest volume in May, June, and July, and slow way down during January and February.

4. Location creates a massive price gap

Looking at cities with at least 50 sales, suburbs like Brentwood and central Nashville have much higher median prices than outer areas like Madison, Antioch, and Goodlettsville.

5. Newer builds and historic homes cost more than mid-century houses


Grouping homes by when they were built created a U-shaped price pattern: 2000+ modern homes and pre-1950 historic homes both sell for higher median prices than houses built between 1950 and 1999. When I filtered out the bulk commercial outliers (keeping sales under $2M), finished square footage showed a clear, steady link to higher sale prices.

Tools I Used

• Database: MySQL (nashville_staging table from Task 1)
• Python: pandas, matplotlib, seaborn, SQLAlchemy, and mysql-connector-python

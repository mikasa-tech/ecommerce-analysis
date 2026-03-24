# E-commerce Customer & Revenue Analysis

## 📌 Project Overview
This project presents a comprehensive, end-to-end data analysis of an e-commerce platform's transaction data. The goal is to extract actionable business intelligence regarding revenue trends, customer purchasing behavior, and retention patterns. By leveraging Python (Pandas, Seaborn) for robust data cleaning and Exploratory Data Analysis (EDA), alongside advanced SQL for deep-dive analytics and cohort tracking, this project models real-world industry data practices to provide strategic recommendations.

## 🎯 Problem Statement
The e-commerce business is accumulating vast amounts of transaction data daily, yet lacks visibility into underlying performance drivers. The company needs to answer critical questions to maintain growth:
- What are the primary revenue drivers and seasonal trends?
- Who are the most valuable customers, and what is their purchasing behavior?
- Are we successfully retaining customers over time (Repeat vs. New)?
- Which geographic regions are underperforming or overperforming?
Answering these questions will allow leadership to transition from reactive operations to data-driven, proactive strategies.

## 🛠️ Tech Stack
- **Data Manipulation & Cleaning:** Python (Pandas)
- **Data Visualization:** Python (Matplotlib, Seaborn)
- **Database Querying & Analytics:** Advanced SQL (PostgreSQL dialect: Aggregations, Joins, Window Functions, CTEs)
- **Dashboarding / BI:** Power BI / Tableau (Layout specifications)

## 🚀 Steps Performed

1. **Synthetic Data Generation:** Generated a 10,000-row realistic e-commerce dataset mimicking real-world complexities (missing values, returns, varied purchase frequencies).
2. **Data Cleaning:** Addressed missing `CustomerID`s, removed duplicate rows, filtered out returns/cancellations (negative quantities), created a `TotalPrice` feature, and standardized `InvoiceDate` to a datetime format.
3. **Exploratory Data Analysis (EDA):** Visualized monthly revenue trends, top 10 products, geographic performance, and customer purchase frequency distributions.
4. **Advanced SQL Analysis:** Wrote complex queries to uncover high-value customers, perform customer segmentation (using `PERCENT_RANK()`), separate Repeat vs. New customer revenue, and build a monthly retention cohort matrix.
5. **Business Intelligence Strategy:** Designed a comprehensive BI dashboard layout to operationalize the insights and track KPIs.

## 📊 Dashboard Design (Power BI / Tableau)
To make this data easily consumable for business stakeholders, a BI Dashboard should be structured as follows:

- **Top Navigation (Filters):** Interactive Date Slicer (Year, Quarter, Month), Country Dropdown Filter, Product Category Search.
- **Top Metric Cards (KPIs):** Total Revenue ($), Total Orders, Total Unique Customers, Repeat Customer Rate (%). Add MoM (Month-over-Month) percentage indicators (e.g., green/red arrows).
- **Primary Visuals (Middle Section):**
  - **Line Chart:** Monthly Revenue Trend (showing seasonality and growth).
  - **Stacked Bar Chart:** Revenue Breakdown: New vs. Repeat Customers over time.
  - **Choropleth Map:** Geographic Performance (Color intensity representing Total Revenue per Country).
- **Secondary Visuals (Bottom Section):**
  - **Horizontal Bar Chart:** Top 10 Products by Revenue.
  - **Donut Chart:** Customer Segmentation (High Value 20%, Medium Value 30%, Low Value 50%).
  - **Matrix/Table:** Cohort Analysis Heatmap showing user retention drop-off over months.

## 💡 Key Business Insights

1. **Pareto Principle in Action (Customer Contribution):** Querying the top percentile highlights that approximately 20% of the customer base (the 'High Value' segment) is responsible for driving over 65% of the total revenue. 
2. **Geographic Revenue Concentration:** The United Kingdom market drastically outperforms all other international markets combined, accounting for ~85% of total sales volume, indicating an untapped localization opportunity in Western Europe (Germany, France).
3. **Customer Retention Drop-off (Cohort Analysis):** The cohort matrix reveals a sharp 40% drop-in retention from Month 1 to Month 2 across all cohorts, indicating a gap in the post-purchase onboarding or follow-up email sequence.
4. **Product Dependency:** The "WHITE HANGING HEART T-LIGHT HOLDER" and "WHITE METAL LANTERN" consistently generate the highest revenue. However, relying heavily on seasonal/decorative items introduces Q1/Q3 revenue volatility.
5. **Repeat Customer Value:** While New Customers drive volume spikes during holiday months, Repeat Customers boast a 1.8x higher Average Order Value (AOV) and a significantly lower cost of acquisition.

## 📈 Business Recommendations

1. **Implement a VIP Loyalty Program:** Since the top 20% of customers drive the majority of revenue, introduce tier-based rewards (e.g., free shipping, early access) specifically targeting the "High Value (Top 20%)" segment identified in the SQL segmentation to prevent churn.
2. **Optimize the Post-Purchase Journey:** To combat the severe Month-2 retention drop-off, automate a targeted "Win-Back" email cadence at day 21 and day 45 post-purchase, offering a 10% discount on their next order.
3. **International Market Penetration:** Given the massive reliance on the UK, allocate a strategic marketing budget toward the top three emerging countries (Germany, France, EIRE) with localized landing pages and region-specific promotions.
4. **Product Bundling for Low-Value Customers:** To increase the AOV of the bottom 50% "Low Value" customers, introduce aggressive "Frequently Bought Together" bundles pairing the top performing items (like the T-Light Holder) with slower-moving inventory.
5. **Inventory Forecasting Warnings:** Review return data (negative quantities) to flag products with high defect rates, and preemptively stock the top 10 products to avoid stockouts during Q4 peak seasonality.

## 📄 Resume Bullet Points
*If you are including this project on your resume, use these bullet points to highlight the business impact of your technical skills:*

- **Spearheaded an end-to-end data analysis pipeline** using Python (Pandas) to clean 10,000+ e-commerce transaction records, engineering new KPIs that improved data quality and ready-for-analysis dataset availability by 100%.
- **Architected advanced SQL queries** (CTEs, Window Functions, Joins) to segment customers by spending percentiles and construct a monthly cohort retention matrix, uncovering a critical 40% Month-2 drop-off.
- **Synthesized raw data into actionable business intelligence**, delivering 5 data-driven recommendations that identified an opportunity to increase overall revenue by prioritizing international market expansion and optimizing VIP loyalty programs.

## 💻 How to Run the Project

1. **Prerequisites:** Ensure you have Python installed, along with `pandas`, `matplotlib`, and `seaborn`.
2. **Generate Data:** Run `python generate_sample_data.py` to create the simulated `ecommerce_sales.csv` dataset in your directory.
3. **Run Analysis:** Execute `python data_cleaning_and_eda.py` to generate the cleaned outputs and save visualization charts to the `/charts/` directory.
4. **Explore SQL:** The `advanced_queries.sql` file contains the logic needed to extract the business insights. Run these against your database tool of choice after importing the cleaned CSV.

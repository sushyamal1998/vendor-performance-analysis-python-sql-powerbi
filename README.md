# Vendor Performance Analysis
_Analyzing vendor purchase, sales, freight data to evalute overall business performance of vendor using Python, SQL, PowerBI._

---
## Contents
- <a href="#overview">Overview</a>
- <a href="#business-problem">Business Problem</a>
- <a href="#dataset">Dataset</a>
- <a href="#technologies--tools">Technologies & Tools</a>
- <a href="#project-structure">Project Structure</a>
- <a href="#data-cleaning--preprocessing">Data Cleaning & Preprocessing</a>
- <a href="#exploratory-data-analysis">Exploratory Data Analysis</a>
- <a href="#research-question--key-finding">Research Queation & Key Finding</a>
- <a href="#dashboard">Dashboard</a>
- <a href="#final-recommendations">Final Recommendations</a>

---
<h2><a class="anchor" id="overview"></a>Overview</h2>
This project analyzes **vendor performance** to generate actionable insights for **purchasing strategies, pricing optimization, and inventory management**. A complete data pipeline was built using SQL for ETL, python for analysis and powerBI for visualization.<br>
The goal is to enable data-driven decision-making by identifying high-performing vendors, uncovering profit opportunities etc.

---
<h2><a class="anchor" id="business-problem"></a>Business Problem</h2>

Effective inventory and sales management are critical in retail sector. This project aim to:
- Determine vendor contribution to sales and prices
- Identify underperforming brand
- Analyze the cost benefit of bulk purchasing
- Investigate inventory turnover inefficiencies

---
<h2><a class="anchor" id="dataset"></a>Dataset</h2>

- Multiple csv files located in `/Data/` folder
- summary table created from ingested data and used for analysis

---
<h2><a class="anchor" id="technologies--tools"></a>Technologies & Tools</h2>

- **Python** (pandas, matplotlib,seaborn,scipy,logging)
- **SQL** (join, common table expression, grouping)
- **PowerBI** (Dax, interactive dashboard)
- **version control:**Git/GitHub
- **jupyter notebook** for analysis and documentation

---
<h2><a class="anchor" id="project-structure"></a>Project Structure</h2>

```
vendor-performance-analysis/
│
├── README.md
├── .gitignore
│
├── notebooks/ # Jupyter notebooks
│ └── Vendor_sales_Analysis.ipynb
│
├── scripts/ # Python scripts for ingestion and processing
│ ├── ingestion_db.py
│ └── vendor_summary.py
│
└── dashboard/ # Power BI dashboard file
└── vendor_performance_dashboard.pbix
```
--- 
<h2><a class="anchor" id="data-cleaning--preprocessing"></a>Data Cleaning & Preprocessing</h2>

- Removed transaction with:
 - Gross Profit <= 0
 - profit margin <= 0
 - sales quantity = 0
- convert datatype, datect outlier, merge table

---
<h2><a class="anchor" id="exploratory-data-analysis"></a>Exploratory Data Analysis</h2>

**Negative value detect:**
- Gross Profit: Min -52,003.45 (loss amking sales)
- Profit Margin: Min - infinity

**Outlier Identified:**
- High freight costs (upto 357k)
- Large Purchase/Actual price

**Correlation Analysis:**
- Weak between Purchase Price and Profit
- Strong between Gross-profit and PurchaseDollars (0.96)
- Strong between Purchase quantity and Sales Quantity(1.00)
- Negative between Profit margin and Sales Price(-0.18)

---
<h2><a class="anchor" id="research-question--key-finding"></a>Research Queation & Key Finding</h2>

- **Top vendor with max profit:**  name DIAGEO NORTH AMERICA INC and profit 17780038.12
- **Brand for promotion:** 198 brands with low sales and high profit margin
- **Inventory Turnover:** Total unsold inventory 2.71M
- **Vendor Profibility:**
  - High vendors: Mean Margin = 31.17%
  - Low vendors: Mean Margin = 41.55%
- **Hypothesis Testing:** significant difference in mean profit margin of top performing and low performing vendor
  

---

<h2><a class="anchor" id="dashboard"></a>Dashboard</h2>

- PowerBI dashboard shows that:
  - Total sales, Total Purchase, profit Margin
  - Inventory Turnover
  - Vendor-wise sales and Gross-profit
  - Vendor wise purchase contribution
  - Performance Heatmap

---

<h2><a class="anchor" id="final-recommendations"></a>Final Recommendations</h2>

- **Focus on Low-Performing Brands:**
  - Brands in the bottom 25% of total sales but with high profit margin potential should receive targeted marketing.
- **Reconsider Underperforming Vendors:** Vendors consistently showing low sales and low margins may need to be renegotiated.
- **Optimize Inventory & Supply Chain:** Products with high sales but low margins may indicate supply chain or pricing inefficiencies.
- Optimize Bulk Order Strategy
- Implement Continuous Monitoring Dashboard

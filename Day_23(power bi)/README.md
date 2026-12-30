# Power BI Basics & Sample Sales Dashboard

## About This Project

This project is part of **Day 23 (Power BI)** and introduces **Microsoft Power BI** from scratch along with a lightweight, Git-friendly sample report called **Sales Dashboard**.

It uses Microsoft's official **Power BI Project (`.pbip`)** format instead of a heavy binary `.pbix` file so that:
- The entire project stays very small (only a few KB).
- Every report page, visual, measure, and query is stored as readable plain text/JSON on GitHub.
- Anyone can open `Sales_Dashboard.pbip` directly in Power BI Desktop without broken local file paths (the sample data is embedded in the model and also included as `sales_data.csv`).

---

# 1. What is Power BI?

**Power BI** is a Business Intelligence (BI) and data visualization tool by Microsoft.

It helps you turn raw data (from Excel, CSV, SQL databases, APIs, web pages, etc.) into **interactive reports and dashboards** so teams can spot trends and make better decisions.

### Why Use Power BI?

- Connects to hundreds of data sources.
- Easy drag-and-drop report building.
- Built-in data cleaning with **Power Query**.
- Powerful calculations with **DAX (Data Analysis Expressions)**.
- Interactive cross-filtering (clicking one chart updates all other visuals).
- Easy sharing through Power BI Service.

---

# 2. Core Components of Power BI

| Component | Purpose |
|---|---|
| **Power BI Desktop** | Free Windows app used to load data, transform it, build models, write DAX, and design reports. |
| **Power BI Service** | Cloud platform (`app.powerbi.com`) for publishing, sharing, scheduling refreshes, and viewing dashboards. |
| **Power BI Mobile** | Mobile app for viewing reports and dashboards on phones and tablets. |
| **Power Query** | Built-in ETL tool (*Extract, Transform, Load*) for cleaning and shaping data using the **M language**. |
| **Data Model (Semantic Model)** | Stores tables, column types, relationships, and DAX measures. |
| **DAX** | Formula language used to create calculated columns, calculated tables, and measures (like Excel formulas, built for tables). |
| **Power BI Gateway** | Connects cloud reports in Power BI Service to on-premises databases for scheduled refreshes. |

---

# 3. Typical Power BI Workflow

```text
   Raw Data (CSV / Excel / SQL / Web)
                  |
                  v
       Power Query (Get & Transform)
       - Clean nulls, fix data types
       - Rename columns, split/merge fields
                  |
                  v
         Data Model / Semantic Model
       - Connect tables (Star Schema)
       - Write DAX Measures
                  |
                  v
       Report View (Design Visuals)
       - KPI Cards, Bar/Column Charts, Tables, Slicers
                  |
                  v
      Power BI Service (Publish & Share)
       - Dashboards, Scheduled Refresh, Row-Level Security
```

---

# 4. Important Power BI Terms for Beginners

| Term | Meaning |
|---|---|
| **Dimension Table** | Describes *who, what, where, when* (e.g., Customers, Products, Regions, Calendar/Date). |
| **Fact Table** | Stores measurable events/numbers (e.g., Sales orders, Units sold, Revenue, Profit). |
| **Star Schema** | Recommended model design: one Fact table in the center connected to multiple Dimension tables. |
| **Measure** | A dynamic DAX calculation evaluated on the fly based on filters (e.g., `Total Revenue = SUM('Sales'[Revenue])`). |
| **Calculated Column** | A column computed row-by-row and stored in the table. |
| **Slicer** | An on-page interactive filter (e.g., filter by Region, Category, or Date). |
| **Report vs. Dashboard** | A **Report** can have multiple pages built from one semantic model; a **Dashboard** (in Power BI Service) is a single-page pinboard of visuals from one or more reports. |
| **`.pbix` vs. `.pbip`** | `.pbix` is a single compressed binary file. **`.pbip`** (Power BI Project) splits the report and semantic model into readable JSON/text folders ideal for Git and GitHub. |

---

# 5. Folder Structure of This Sample Project

```text
Day_23(power bi)/
│
├── README.md
├── sales_data.csv                           # Raw sample dataset (20 retail orders)
├── Sales_Dashboard.pbip                     # Power BI Project entry point
│
├── Sales_Dashboard.Report/                  # Report layer (PBIR format)
│   ├── definition.pbir                      # Links report to ../Sales_Dashboard.SemanticModel
│   └── definition/
│       ├── version.json                     # PBIR definition version (2.0.0)
│       ├── report.json                      # Theme & report-level settings
│       └── pages/
│           ├── pages.json                   # Page order & active landing page
│           └── sales_overview/
│               ├── page.json                # Canvas size (1280 x 720) & page name
│               └── visuals/
│                   ├── kpi_total_revenue/visual.json
│                   ├── kpi_total_profit/visual.json
│                   ├── kpi_total_units/visual.json
│                   ├── kpi_profit_margin/visual.json
│                   ├── chart_revenue_by_region/visual.json
│                   ├── chart_revenue_by_category/visual.json
│                   └── table_sales_details/visual.json
│
└── Sales_Dashboard.SemanticModel/           # Semantic Model layer (TMSL format)
    ├── definition.pbism                     # Semantic model metadata/version
    └── model.bim                            # Sales table, embedded M query, and DAX measures
```

---

# 6. About Our Sample Dashboard (`Sales Overview`)

The sample report analyzes **20 retail sales orders** across **4 regions**, **3 product categories**, and **10 months (Jan–Oct 2026)**.

### Dashboard Layout (`1280 × 720`)

```text
+-----------------+-----------------+-----------------+-----------------+
|  Total Revenue  |  Total Profit   | Total Units Sold|  Profit Margin  |
|    1,602,000    |     450,750     |       380       |      28.1%      |
+-----------------+-----------------+-----------------+-----------------+
|                                   |                                   |
|   Clustered Column Chart:         |   Clustered Bar Chart:            |
|   Total Revenue by Region         |   Total Revenue & Profit          |
|   (South, West, North, East)      |   by Category                     |
|                                   |                                   |
+-----------------------------------+-----------------------------------+
|                                                                       |
|   Table Visual: Sales Details                                         |
|   OrderID | OrderDate | Region | Category | Product | Units | Rev ... |
|                                                                       |
+-----------------------------------------------------------------------+
```

### DAX Measures Used (`Sales_Dashboard.SemanticModel/model.bim`)

| Measure | DAX Formula | Format | Result |
|---|---|---|---|
| **Total Revenue** | `SUM('Sales'[Revenue])` | `#,##0` | `1,602,000` |
| **Total Profit** | `SUM('Sales'[Profit])` | `#,##0` | `450,750` |
| **Total Units Sold** | `SUM('Sales'[Units])` | `#,##0` | `380` |
| **Profit Margin** | `DIVIDE([Total Profit], [Total Revenue], 0)` | `0.0%` | `28.1%` |

> **Tip:** Always prefer `DIVIDE(numerator, denominator, 0)` instead of `/` in DAX because `DIVIDE()` safely handles divide-by-zero errors!

### Key Insights from the Sample Data

**By Region:**

| Region | Revenue | Profit |
|---|---:|---:|
| South | 615,000 | 157,200 |
| West | 507,600 | 142,600 |
| North | 271,100 | 80,200 |
| East | 208,300 | 70,750 |

**By Category:**

| Category | Revenue | Profit |
|---|---:|---:|
| Electronics | 1,128,400 | 300,950 |
| Furniture | 398,100 | 119,400 |
| Office Supplies | 75,500 | 30,400 |

- **Top Region:** South (`615,000` revenue).
- **Top Category:** Electronics (`1,128,400` revenue — over 70% of total sales).
- **Overall Profit Margin:** `28.1%`.

---

# 7. How to Open This Report in Power BI Desktop

### Option A: Open the `.pbip` Project Directly

1. Install **Power BI Desktop** (Windows, free from the Microsoft Store or Microsoft website).
2. If you are on an older version of Power BI Desktop, enable the project/PBIR options under:
   - **File → Options and settings → Options → Preview features**
   - Enable **Power BI Project (.pbip) save option** and **Store reports using enhanced metadata format (PBIR)**, then restart Power BI Desktop.
3. Double-click `Sales_Dashboard.pbip` (or open it via **File → Open report**).
4. Click **Refresh** on the Home ribbon to load the embedded sample data into the visuals.

> **Note:** Since the semantic model embeds the 20 rows inside an inline Power Query `#table(...)` expression, it works on any machine with no local file path changes needed.

### Option B: Build It Yourself from `sales_data.csv`

If you want to practice from scratch:
1. Open Power BI Desktop → **Get data → Text/CSV** → select `sales_data.csv`.
2. Click **Transform Data** to inspect column types in Power Query, then **Close & Apply**.
3. Create the 4 DAX measures listed in Section 6 (**Modeling → New measure**).
4. Add 4 **Card** visuals, 1 **Clustered Column Chart** (`Region` vs `Total Revenue`), 1 **Clustered Bar Chart** (`Category` vs `Total Revenue` & `Total Profit`), and 1 **Table** visual.
5. Click any bar or column to see Power BI's interactive cross-filtering in action!

---

# 8. Learning Outcome

After completing Day 23, you will understand:
- What Power BI is and how Power BI Desktop, Service, Power Query, and DAX fit together.
- The end-to-end BI workflow from raw CSV data to an interactive dashboard.
- Essential concepts like Fact vs. Dimension tables, Star Schema, Measures, and `.pbip` vs. `.pbix`.
- How a real Power BI Project (`.pbip`) stores reports (`PBIR`), semantic models (`model.bim`), and DAX measures cleanly for Git/GitHub.

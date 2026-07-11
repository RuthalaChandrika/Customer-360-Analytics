📌 Project Overview:
Banks manage thousands of customers across multiple branches, account types, and investment products. However, business teams often struggle to identify high-value customers, analyze branch performance, and understand customer investment behavior.
This project addresses these challenges by building a Customer 360 Analytics Dashboard, enabling stakeholders to monitor customer value, branch performance, investment trends, and customer segmentation.

Business Problem:
A bank has branches across multiple regions and offers various investment products to different types of customers. Although the bank tracks customer transactions, balances, investments, and branch financial performance, management lacks visibility into:
Which customers generate the highest value for the bank.
Which investment products drive the most customer engagement.
Which branches are truly profitable.
Which regions have the highest growth potential.
How customer behavior impacts branch profitability.

🛠 Tech Stack:
| Technology | Purpose                   |
| ---------- | ------------------------- |
| Python     | Data Cleaning & EDA       |
| Pandas     | Data Manipulation         |
| NumPy      | Numerical Analysis        |
| Matplotlib | Data Visualization        |
| Seaborn    | Statistical Visualization |
| Power BI   | Dashboard Development     |
| DAX        | Measures & KPIs           |
| GitHub     | Version Control           |


📂 Dataset
The project uses three datasets.
1️⃣ Bank Data:
Contains branch-level financial information.
Column
Branch_ID
City
Region
Firm_Revenue
Expenses
Profit_Margin
2️⃣ Customer Data:
Contains customer demographic information.
Column
Customer_ID
Age
Customer_Type
City
Region
Bank_Name
Branch_ID
3️⃣ Transaction Data:
Contains customer transaction and investment information.
Column
Transaction_ID
Customer_ID
Account_Type
Total_Balance
Transaction_Amount
Investment_Amount
Investment_Type
Transaction_Date

🔄 Project Workflow:
Raw CSV Files
       │
       ▼
Data Cleaning (Python)
       │
       ▼
Exploratory Data Analysis (EDA)
       │
       ▼
Merge All Datasets
       │
       ▼
Customer 360 Dataset
       │
       ▼
Power BI Dashboard
       │
       ▼
Business Insights & Recommendations

Data Cleaning:
The following preprocessing steps were performed:
Removed duplicate records
Checked missing values
Filled missing numerical values
Filled missing categorical values
Standardized text formatting
Converted transaction dates into datetime format
Validated customer IDs across datasets
Identified outliers using the IQR method
Checked invalid age values
Verified negative balances and transaction amounts

📈 Exploratory Data Analysis (EDA):
Bank Analysis:-
Revenue by Region
Revenue by City
Profit Margin by Region
Revenue vs Expenses
Correlation Heatmap
Revenue Distribution
Outlier Detection
Customer Analysis:-
Customer Type Distribution
Customer Distribution by Region
Customer Distribution by Bank
Age Distribution
Customer Count per Branch
Customer Distribution by City
Transaction Analysis:-
Total Balance by Customer
Transaction Amount by Customer
Investment Amount by Customer
Investment Type Distribution
Account Type Distribution
Total Balance by Account Type
Transaction Trend Over Time


Customer 360 Analysis:
Merged all three datasets to answer business questions.
Created custom metric:
Customer Value = Total Balance + Investment Amount
📊 Power BI Dashboard:
The project contains three interactive dashboards.


1️⃣ Executive Dashboard:
KPIs:-
Total Customers
Total Transactions
Total Balance
Total Investment
Total Revenue
Total Branches
Visuals:-
Customer Type Distribution
Investment by Region
Account Type Distribution
Customer Distribution by Region
Top High-Value Customers
Interactive Slicers
2️⃣ Branch Performance Dashboard:
Visuals:-
Customer Value by Branch
Revenue by Branch
Revenue vs Profit Margin
Profit Margin by Region
Branch Distribution by Region
Branch Distribution by City
Slicers:-
Branch
Region
Customer Type
Account Type
3️⃣ Customer Insights Dashboard:
Visuals:-
Investment by Customer Type
Total Balance by Customer Type
Investment Type Distribution
Monthly Transaction Trend
Top High-Value Customers
Customer Age Distribution
Slicers:-
Customer Type
Age
Region
Account Type
Investment Type


💡 Business Recommendations:
Customer Growth:-
Launch premium banking programs for high-value customers.
Develop personalized investment plans for Employee and Individual customer segments.
Improve data quality by reducing "Unknown" customer classifications.
Branch Performance:-
Allocate experienced relationship managers to top-performing branches.
Analyze low-profit branches to identify cost optimization opportunities.
Replicate successful strategies from high-performing branches across the network.
Investment Strategy:-
Promote investment products in regions with lower participation.
Introduce targeted campaigns based on customer type and age group.
Strengthen cross-selling opportunities for customers with high balances but low investment activity.


📈 Project Outcomes:
Integrated 3 banking datasets into a unified Customer 360 model.
Built an interactive Power BI dashboard with multiple analytical views.
Identified high-value customers, investment trends, and branch performance.
Delivered business recommendations to support strategic banking decisions.
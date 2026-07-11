import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# # bank_data=pd.read_csv("bank_data.csv",index_col=False)
# customer_data=pd.read_csv("customer_data.csv",index_col=False)
# transaction_data=pd.read_csv("transaction_data.csv",index_col=False)
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
bank_data = pd.read_csv(DATA_DIR / "bank_data.csv")
customer_data = pd.read_csv(DATA_DIR / "customer_data.csv")
transaction_data = pd.read_csv(DATA_DIR / "transaction_data.csv")
print("size of data:",len(bank_data))
print("size of data:",len(customer_data))
print("size of data:",len(transaction_data))
# bank dataset cleaning
print(bank_data.columns)
print(bank_data.isnull().sum())
print(bank_data["Firm_Revenue"])
print((bank_data["Firm_Revenue"].isnull().sum()/len(bank_data["Firm_Revenue"]))*100)
bank_data["Firm_Revenue"]=bank_data["Firm_Revenue"].fillna(0)
print(bank_data.isnull().sum())
print(bank_data["Firm_Revenue"].dtype)
q1=bank_data["Firm_Revenue"].quantile(0.25)
q3=bank_data["Firm_Revenue"].quantile(0.75)
IQR=q3-q1
lower=q1-1.5*IQR
upper=q3+1.5*IQR
outliers=bank_data[(bank_data["Firm_Revenue"]<lower) | (bank_data["Firm_Revenue"]>upper)]
print(outliers)
# customer_data cleaning
print(customer_data.columns)
print(customer_data["Age"])
print(customer_data.dtypes)
print(customer_data.isnull().sum())
customer_data["Age"]=customer_data["Age"].fillna(customer_data["Age"].median())
print(customer_data["Customer_Type"])
customer_data["Customer_Type"]=customer_data["Customer_Type"].fillna("unknown")
print(customer_data["City"])
customer_data["City"]=customer_data["City"].fillna("unknown")
print(customer_data.isnull().sum())
customer_data["City"]=customer_data["City"].str.title()
customer_data["Customer_Type"]=customer_data["Customer_Type"].str.title()
print(customer_data["City"],customer_data["Customer_Type"])
invalid_customers=customer_data[
    (customer_data["Age"] < 18) |
    (customer_data["Age"] > 100)
]
print(invalid_customers)
missing_customers = (
    set(transaction_data["Customer_ID"])
    - set(customer_data["Customer_ID"])
)
missing_branches = (
    set(customer_data["Branch_ID"])
    - set(bank_data["Branch_ID"])
)
print(missing_branches)
print(missing_customers)
print(customer_data["Branch_ID"].duplicated().sum())
# transaction data
print(transaction_data.columns)
print(transaction_data.describe())
print(transaction_data.dtypes)
transaction_data["Account_Type"]=transaction_data["Account_Type"].str.title()
transaction_data["Investment_Type"]=transaction_data["Investment_Type"].str.title()
print(transaction_data["Transaction_ID"].duplicated().sum())
print(transaction_data["Customer_ID"].duplicated().sum())
print(transaction_data.isnull().sum())
transaction_data["Transaction_Date"] = pd.to_datetime(
    transaction_data["Transaction_Date"]
)
print(transaction_data[
    transaction_data["Transaction_Amount"] < 0
])
print(transaction_data[transaction_data["Total_Balance"]<0])
print(transaction_data[transaction_data["Transaction_Amount"]<0])
print(transaction_data[transaction_data["Investment_Amount"]<0])
bank_data.drop_duplicates(inplace=True)
customer_data.drop_duplicates(inplace=True)
transaction_data.drop_duplicates(inplace=True)
print("size of data:",len(bank_data))
print("size of data:",len(customer_data))
print("size of data:",len(transaction_data))

# customer_data.to_csv("cleaned_customer_data.csv", index=False)
# bank_data.to_csv("cleaned_bank_data.csv",index=False)
# transaction_data.to_csv("cleaned_transaction_data.csv" \
# "",index=False)
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CLEANED_DIR = DATA_DIR / "cleaned"
# Create the folder if it doesn't exist
CLEANED_DIR.mkdir(parents=True, exist_ok=True)
bank_data.to_csv(CLEANED_DIR / "cleaned_bank_data.csv", index=False)
customer_data.to_csv(CLEANED_DIR / "cleaned_customer_data.csv", index=False)
transaction_data.to_csv(CLEANED_DIR / "cleaned_transaction_data.csv", index=False)
# EDA (Exploratory Data Analysis)
top_branches = (
    bank_data.groupby("Branch_ID")["Firm_Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
print(top_branches)
region=bank_data.groupby("Region")["Firm_Revenue"].agg(["count","mean","sum"]).sort_values(by="mean",ascending=False).head(10)
print(region)
plt.figure(figsize=(6,6))
sns.barplot(x=region.index,y=region["mean"].values)
plt.show()
city = (
    bank_data.groupby("City")["Firm_Revenue"]
    .agg(["count", "mean","sum"])
    .sort_values(by="mean", ascending=False)
)
print(city)
fig, ax = plt.subplots(1, 2, figsize=(14, 5))
# Count Bar Chart
ax[0].bar(city.index, city["count"], color="skyblue")
ax[0].set_title("Number of Firms by City")
ax[0].set_xlabel("City")
ax[0].set_ylabel("Count")
ax[0].tick_params(axis="x", rotation=45)
# Mean Bar Chart
ax[1].bar(city.index, city["mean"], color="orange")
ax[1].set_title("Average Firm Revenue by City")
ax[1].set_xlabel("City")
ax[1].set_ylabel("Average Revenue")
ax[1].tick_params(axis="x", rotation=45)
plt.tight_layout()
plt.show()
expenses=bank_data.groupby("Region")["Expenses"].mean().sort_values(ascending=False)
print(expenses)
sns.barplot(x=expenses.index,y=expenses.values,color="pink")
plt.show()
margin=bank_data.groupby("Region")["Profit_Margin"].mean().sort_values(ascending=False)
print(margin)
margin_city=bank_data.groupby("City")["Profit_Margin"].mean().sort_values(ascending=False)
print(margin_city)
fig,ax=plt.subplots(1,2,figsize=(14,9))
ax[0].bar(margin.index,margin.values,color="yellow")
ax[0].set_title("margin by Region")
ax[0].set_xlabel("Region")
ax[0].set_ylabel("margin")
ax[1].bar(margin_city.index,margin_city.values,color="yellow")
ax[1].set_title("margin by city")
ax[1].set_xlabel("city")
ax[1].set_ylabel("margin")
plt.show()
plt.figure(figsize=(6,6))
sns.scatterplot(x=bank_data["Expenses"],y=bank_data["Firm_Revenue"],data=bank_data,color="blue")
plt.show()
corr=bank_data.corr(numeric_only=True)
plt.title("Correlation Matrix")
sns.heatmap(corr,annot=True)
plt.show()
plt.figure(figsize=(6,6))
sns.histplot(bank_data["Firm_Revenue"],kde=True)
plt.show()
fig,ax=plt.subplots(1,3,figsize=(14,9))
ax[0].boxplot(bank_data["Firm_Revenue"])
ax[0].set_title("Firm Revenue")
ax[1].boxplot(bank_data["Expenses"])
ax[1].set_title("Expenses")
ax[2].boxplot(bank_data["Profit_Margin"])
ax[2].set_title("Profit Margin")
plt.tight_layout()
plt.show()

customer_data
print(customer_data.columns)
print(customer_data.head(10))
customer_type=customer_data["Customer_Type"].value_counts()
print(customer_type)
plt.figure(figsize=(6,6))
customer_type.plot(kind="bar",color="Yellow")
plt.title("Customer Distribution by Type")
plt.xlabel("Customer Type")
plt.ylabel("Number of Customers")
plt.show()
customer_region=customer_data["Region"].value_counts()
print(customer_region)
plt.figure(figsize=(6,6))
customer_region.plot(kind="bar",color="pink")
plt.title("Customer Distribution by  region")
plt.xlabel("Region")
plt.ylabel("Number of Customers")
plt.show()
customer_bank=customer_data["Bank_Name"].value_counts()
print(customer_bank)
plt.figure(figsize=(6,6))
customer_bank.plot(kind="bar",color="blue")
plt.title("Customer Distribution by  bank")
plt.xlabel("Bank")
plt.ylabel("Number of Customers")
plt.show()
print(customer_data["Age"].describe())
plt.figure(figsize=(6,6))
sns.histplot(customer_data["Age"],bins=30,kde=True)
plt.title("Customer Age Distribution")
plt.show()
plt.figure(figsize=(6,6))
sns.boxplot(data=customer_data,x="Customer_Type",y="Age")
plt.show()
customer_per_branch=customer_data.groupby("Branch_ID").size().sort_values(ascending=False)
print(customer_per_branch.head(10))
plt.figure(figsize=(10,5))
customer_per_branch.head(10).plot(kind="bar", color="green")
plt.title("Top 10 Branches by Customer Count")
plt.xlabel("Branch ID")
plt.ylabel("Number of Customers")
plt.xticks(rotation=45)
plt.show()
customer_city=customer_data["City"].value_counts()
print(customer_city)
plt.figure(figsize=(10,5))
customer_city.head(10).plot(kind="bar", color="orange")
plt.title("Top 10 Cities by Customer Count")
plt.xlabel("City")
plt.ylabel("Number of Customers")
plt.xticks(rotation=45)
plt.show()
customer_data["Age_group"]=pd.cut(
    customer_data["Age"],
    bins=[18,30,45,60,100],
    labels=["18-30","31-45","46-60","60+"]
)
age_group=customer_data["Age_group"].value_counts().sort_values(ascending=False)
plt.figure(figsize=(6,4))
age_group.plot(kind="bar")
plt.title("Customer Distribution by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Number of Customers")
plt.show()

transaction_data
print(transaction_data.head(10))
plt.figure(figsize=(10,5))
top_customers_balance=transaction_data.groupby("Customer_ID")["Total_Balance"].sum().sort_values(ascending=False).head(10)
print(top_customers_balance)
top_customers_balance.plot(kind="bar")
plt.title("Top 10 Customers by Total Balance")
plt.xlabel("Customer ID")
plt.ylabel("Total Balance")
plt.show()
top_customers_transaction=transaction_data.groupby("Customer_ID")["Transaction_Amount"].sum().sort_values(ascending=False).head(10)
print(top_customers_transaction)
top_customers_transaction.plot(kind="bar")
plt.title("Top 10 Customers by Transaction Amount")
plt.xlabel("Customer ID")
plt.ylabel("Transaction Amount")
plt.show()
account_type_count=transaction_data["Account_Type"].value_counts()
print(account_type_count)
account_type_count.plot(kind="bar")
plt.title("Account type values")
plt.show()
top_customer_invest=transaction_data.groupby("Customer_ID")["Investment_Amount"].sum().sort_values(ascending=False).head(10)
top_customer_invest.plot(kind="bar")
plt.title("Top 10 Customers by Investment Amount")
plt.xlabel("Customer ID")
plt.ylabel("Investment Amount")
plt.show()
invest_count=transaction_data["Investment_Type"].value_counts().sort_values(ascending=False).head(10)
print(invest_count)
account_type_balance=transaction_data.groupby("Account_Type")["Total_Balance"].mean().sort_values(ascending=False)
print(account_type_balance)
account_type_balance.plot(kind="bar")
plt.title("Acount type by Total Balance")
plt.xlabel("Acount type")
plt.ylabel("Total Balance")
plt.show()
account_type_amount=transaction_data.groupby("Account_Type")["Transaction_Amount"].sum().sort_values(ascending=False)
print(account_type_amount)
account_type_amount.plot(kind="bar")
plt.title("Acount type by Transaction Amount")
plt.xlabel("Acount type")
plt.ylabel("Transaction Amount")
plt.show()
account_type_invest=transaction_data.groupby("Account_Type")["Investment_Amount"].sum().sort_values(ascending=False).head(10)
print(account_type_invest)
account_type_invest.plot(kind="bar")
plt.title("Acount type by Investment Amount")
plt.xlabel("Acount type")
plt.ylabel("Investment Amount")
plt.show()
invest_type=transaction_data.groupby("Investment_Type")["Investment_Amount"].sum().sort_values(ascending=False)
print(invest_type)
invest_type.plot(kind="bar")
plt.title("Investment_Type by Investment Amount")
plt.xlabel("Investment Type")
plt.ylabel("Investment Amount")
plt.show()
invest_type_amount=transaction_data.groupby("Investment_Type")["Transaction_Amount"].sum().sort_values(ascending=False)
print(invest_type_amount)
invest_type_amount.plot(kind="bar")
plt.title("Investment_Type by Transaction Amount")
plt.xlabel("Investment Type")
plt.ylabel("Transaction Amount")
plt.show()
invest_type_balance=transaction_data.groupby("Investment_Type")["Total_Balance"].sum().sort_values(ascending=False)
print(invest_type_balance)
invest_type_balance.plot(kind="bar")
plt.title("Investment_Type by Total Balance")
plt.xlabel("Investment Type")
plt.ylabel("Total Balance")
plt.show()
transaction_data["Month"]=transaction_data["Transaction_Date"].dt.to_period("M")
print(transaction_data)
monthly_transaction=transaction_data.groupby("Month")["Transaction_Amount"].sum()
print(monthly_transaction)
monthly_transaction.plot(figsize=(10,5))
plt.title("Monthly Transaction Amount")
plt.show()
corr=transaction_data[["Total_Balance",
     "Transaction_Amount",
     "Investment_Amount"]].corr()
sns.heatmap(corr,annot=True)
plt.show()
sns.histplot(transaction_data["Transaction_Amount"])
plt.show()
sns.histplot(transaction_data["Total_Balance"])
plt.show()
sns.histplot(transaction_data["Investment_Amount"])
plt.show()
sns.boxplot(
    y=transaction_data["Transaction_Amount"]
)
plt.show()

customer_transaction=pd.merge(
    customer_data,
    transaction_data,
    on="Customer_ID",
    how="inner"
)
print(customer_transaction)
print(customer_transaction.shape)
customer_balance=(customer_transaction.groupby("Customer_Type")["Total_Balance"]
.mean().sort_values(ascending=False))
print(customer_balance)
customer_balance.plot(kind="bar")
plt.title("Average Balance by Customer Type")
plt.ylabel("Average Balance")
plt.show()
# Insight:
#   Customers with an Unknown customer type have the highest average account balance.
    #    Since "Unknown" is likely due to missing data, it should be investigated further. 
    #    Among identified customer types, Individual customers maintain the highest average 
    #    balance, making them an important segment for premium banking and investment products.
customer_investment=(customer_transaction.groupby("Customer_Type")["Investment_Amount"]
.sum().sort_values(ascending=False))
print(customer_investment)
customer_investment.plot(kind="bar",color="orange")
plt.title("Investment Amount by Customer Type")
plt.show()
# insight:
# Employee customers contribute the highest total investment amount, followed closely by 
# Individual customers. This indicates that Employee customers are more engaged with investment 
# products and are strong candidates for targeted wealth management offerings.
customer_transaction["Age_Group"]=pd.cut(
    customer_transaction["Age"],
    bins=[18,30,45,60,100],
    labels=["18-30","31-45","46-60","60+"]
)
age_investment=(customer_transaction.groupby("Age_Group")["Investment_Amount"]
.sum().sort_values(ascending=False))
age_investment.plot(kind="bar",color="yellow")
plt.title("Investment by Age Group")
plt.show()
# insight:
# Customers aged 31–45 years contribute the highest investment amount, suggesting 
# that middle-aged customers have the greatest investment potential and should be 
# the focus of investment marketing campaigns.
region_investment=(customer_transaction.groupby("Region")["Investment_Amount"]
.sum().sort_values(ascending=False))
print(region_investment)
region_investment.plot(kind="bar",color="pink")
plt.title("Investment by Region")
plt.show()
# insight:
# The North region generates the highest investment amount, indicating stronger 
# customer investment activity. The bank can continue promoting investment products 
# in this region while exploring opportunities to increase investment participation in the South region.
account_balance=(customer_transaction.groupby("Account_Type")["Total_Balance"]
.mean().sort_values(ascending=False))
print(account_balance)
account_balance.plot(kind="bar")
plt.title("Average Balance by Account Type")
plt.show()
# insight:
# Customers with Current accounts maintain the highest average balance, although the differences 
# between account types are relatively small. This suggests that all account types contribute similarly 
# to customer balances.
top_customers = (
    customer_transaction
    .groupby("Customer_ID")
    .agg({
        "Total_Balance":"sum",
        "Transaction_Amount":"sum",
        "Investment_Amount":"sum"
    })
)
top_customers["Customer_Value"] = (
    top_customers["Total_Balance"] +
    top_customers["Investment_Amount"]
)
top_customers = (
    top_customers
    .sort_values("Customer_Value",ascending=False)
    .head(10)
)
print(top_customers)
# insight:
# The analysis identified the top 10 high-value customers based on a combined Customer Value
#  metric (Total Balance + Investment Amount). These customers represent valuable relationships 
# and are ideal candidates for premium banking services, personalized investment advice, and 
# customer retention programs.

customer360=pd.merge(
    customer_transaction,
    bank_data,
    on="Branch_ID",
    how="inner"
)
print(customer360.head(10))
print(customer360.shape)
print("Which branches serve the highest-value customers?")
customer360["Customer_Value"]=(customer360["Total_Balance"]+customer360["Investment_Amount"])
branch_value=customer360.groupby("Branch_ID")["Customer_Value"].sum().sort_values(ascending=False)
print(branch_value.head(10))
plt.figure(figsize=(10,5))
branch_value.head(10).plot(kind="bar",color="green")
plt.title("Top 10 Branches by Customer Value")
plt.xlabel("Branch ID")
plt.ylabel("Customer Value")
plt.show()
# Insight:
# Branch 1958 serves the highest-value customers, making it a strong candidate for premium banking services,
#  wealth management, and customer retention initiatives.

print("Which regions generate the highest customer investments?")
region_investment = (
    customer360
    .groupby("Region_x")["Investment_Amount"]
    .sum()
    .sort_values(ascending=False)
)
print(region_investment)
plt.figure(figsize=(6,5))
region_investment.plot(kind="bar", color="orange")
plt.title("Customer Investment by Region")
plt.xlabel("Region")
plt.ylabel("Investment Amount")
plt.show()
# Insight:
# The North region records the highest customer investment amount, indicating stronger
# customer participation in investment products compared to other regions.

print("Do profitable branches also have high-value customers?")
branch_profit = (
    customer360
    .groupby("Branch_ID")
    .agg({
        "Customer_Value": "sum",
        "Profit_Margin": "mean"
    })
)
print(branch_profit.head())
plt.figure(figsize=(8,6))
sns.scatterplot(
    data=branch_profit,
    x="Profit_Margin",
    y="Customer_Value"
)
plt.title("Profit Margin vs Customer Value")
plt.xlabel("Profit Margin")
plt.ylabel("Customer Value")
plt.show()
# Insight:
# Customer value and branch profit margin do not always move together, suggesting that operational 
# costs and other business factors also influence branch profitability.

print("Which branch has the highest average customer balance?")
branch_balance = (
    customer360
    .groupby("Branch_ID")["Total_Balance"]
    .mean()
    .sort_values(ascending=False)
)
print(branch_balance.head(10))
plt.figure(figsize=(10,5))
branch_balance.head(10).plot(kind="bar", color="purple")
plt.title("Top 10 Branches by Average Customer Balance")
plt.xlabel("Branch ID")
plt.ylabel("Average Balance")
plt.show()
# Insight:
# Branch 1556 has the highest average customer balance, indicating a concentration of 
# financially strong customers who may benefit from premium financial products.
print("Which Customer Type Generates the Highest Branch Revenue?")
customer_type_revenue = (
    customer360
    .groupby("Customer_Type")["Firm_Revenue"]
    .mean()
    .sort_values(ascending=False)
)
print(customer_type_revenue)
customer_type_revenue.plot(kind="bar", color="teal")
plt.title("Average Branch Revenue by Customer Type")
plt.ylabel("Average Firm Revenue")
plt.show()
# Insight:
# Employee customers contribute the highest average branch revenue, making 
# them a valuable customer segment for targeted banking and investment offerings.
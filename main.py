import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_excel("data/customer_churn_dataset.xlsx")

# Basic Information

print("First 5 rows")
print(data.head())

print("\n Dataset Info")
print(data.info())

print("\n Dataset Shape")
print(data.shape)

print("\n Missing Values")
print(data.isnull().sum())

print("\n Duplicates")
print(data.duplicated().sum())

print("\n Column Names")
print(data.columns.tolist())

# EDA

print("\n Churn Distribution")
print(data["Churn"].value_counts())

print("\n Contract Types")
print(data["ContractType"].value_counts())

print("\n Payment Methods")
print(data["PaymentMethod"].value_counts())

print("\n Region Distribution")
print(data["Region"].value_counts())

print("\n Satisfaction Score Summary")
print(data["SatisfactionScore"].describe())

print("\n Monthly Charges Summary")
print(data["MonthlyCharges"].describe())

# Visualization

plt.figure(figsize=(6,4))

sns.countplot(x="Churn",data = data)

plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")
plt.show()


plt.figure(figsize=(8,5))

sns.countplot(x="ContractType", hue="Churn", data=data)

plt.title("Contract Type vs Churn")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")

plt.show()

plt.figure(figsize=(8,5))

sns.histplot(data["SatisfactionScore"], bins=10)

plt.title("Satisfaction Score Distribution")
plt.xlabel("Satisfaction Score")
plt.ylabel("Frequency")

plt.show()

plt.figure(figsize=(8,5))

sns.histplot(data["MonthlyCharges"], bins=20)

plt.title("Monthly Charges Distribution")
plt.xlabel("Monthly Charges")
plt.ylabel("Frequency")

plt.show()

plt.figure(figsize=(8,5))

sns.boxplot(x="Churn", y="MonthlyCharges", data=data)

plt.title("Monthly Charges vs Churn")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")

plt.show()

plt.figure(figsize=(8,5))

sns.boxplot(x="Churn", y="SatisfactionScore", data=data)

plt.title("Satisfaction Score vs Churn")
plt.xlabel("Churn")
plt.ylabel("Satisfaction Score")

plt.show()

plt.figure(figsize=(8,5))

sns.boxplot(x="Churn", y="NumberOfComplaints", data=data)

plt.title("Complaints vs Churn")
plt.xlabel("Churn")
plt.ylabel("Number of Complaints")

plt.show()

# Correlation Heatmap

numeric_data = data.select_dtypes(include=["int64", "float64"])

plt.figure(figsize=(10,6))

sns.heatmap(numeric_data.corr(), annot=True, cmap="coolwarm")

plt.title("Correlation Heatmap")

plt.show()

churn_by_contract = pd.crosstab(
    data["ContractType"],
    data["Churn"],
    normalize="index"
) * 100

print(churn_by_contract)

# Churn Percentage by Contract Type

churn_percent = pd.crosstab(
    data["ContractType"],
    data["Churn"],
    normalize="index"
) * 100

churn_percent.plot(
    kind="bar",
    stacked=True,
    figsize=(8,5)
)

plt.title("Churn Percentage by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Percentage")

plt.legend(title="Churn")

plt.show()

plt.figure(figsize=(8,5))

sns.boxplot(x="Churn", y="TenureMonths", data=data)

plt.title("Tenure Months vs Churn")
plt.xlabel("Churn")
plt.ylabel("Tenure Months")

plt.show()

# Revenue loss due to churn

churned_customers = data[data["Churn"] == "Yes"]

revenue_loss = churned_customers["TotalCharges"].sum()

print("\nTOTAL REVENUE LOST DUE TO CHURN")
print(round(revenue_loss, 2))

# Customer Segmentation

def customer_segment(monthly_charge):

    if monthly_charge < 50 :
        return "Low Value"
    elif monthly_charge < 100 :
        return "Medium Value"
    else:
        return "High Value"
    
data ["CustomerSegment"] = data ["MonthlyCharges"].apply(customer_segment)

print("\n Customer Segments")
print(data["CustomerSegment"].value_counts())

plt.figure(figsize=(8,5))

sns.countplot(
    x="CustomerSegment",
    hue="Churn",
    data=data
)

plt.title("Customer Segment vs Churn")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")

plt.show()

# Export cleaned dataset

data.to_csv(
    "cleaned_customer_churn_data.csv",
    index=False
)

print("\nCleaned dataset exported successfully!")
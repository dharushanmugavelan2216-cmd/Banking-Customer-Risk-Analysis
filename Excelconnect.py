import pandas as pd

file_path = "Banking_Loan.xlsx"

df = pd.read_excel(file_path)

# print(df.head())
# print(df.shape)

import matplotlib.pyplot as plt

default_count = df["Default"].value_counts().sort_index()

default_count.plot(kind="bar")

plt.title("Loan Default Analysis")
plt.xlabel("Default Status")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


loan_purpose = df["LoanPurpose"].value_counts()

loan_purpose.plot(kind="bar", figsize=(8, 5))

plt.title("Loan Purpose Analysis")
plt.xlabel("Loan Purpose")
plt.ylabel("Number of Loans")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


employment = df["EmploymentType"].value_counts()

employment.plot(kind="bar", figsize=(8, 5))

plt.title("Employment Type Analysis")
plt.xlabel("Employment Type")
plt.ylabel("Number of Customers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


education = df["Education"].value_counts()

education.plot(kind="bar", figsize=(8, 5))

plt.title("Education Analysis")
plt.xlabel("Education")
plt.ylabel("Number of Customers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


marital = df["MaritalStatus"].value_counts()

marital.plot(kind="bar", figsize=(8, 5))

plt.title("Marital Status Analysis")
plt.xlabel("Marital Status")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


loan_amount = df.groupby("LoanPurpose")["LoanAmount"].mean()

loan_amount.plot(kind="bar", figsize=(8, 5))

plt.title("Average Loan Amount by Purpose")
plt.xlabel("Loan Purpose")
plt.ylabel("Average Loan Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


income = df.groupby("EmploymentType")["Income"].mean()

income.plot(kind="bar", figsize=(8, 5))

plt.title("Average Income by Employment Type")
plt.xlabel("Employment Type")
plt.ylabel("Average Income")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


credit_score = df.groupby("Default")["CreditScore"].mean()

credit_score.plot(kind="bar", figsize=(8, 5))

plt.title("Average Credit Score by Default Status")
plt.xlabel("Default Status (0 = No Default, 1 = Default)")
plt.ylabel("Average Credit Score")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


loan_term = df.groupby("LoanTerm")["Default"].mean() * 100

loan_term.plot(kind="bar", figsize=(8, 5))

plt.title("Default Rate by Loan Term")
plt.xlabel("Loan Term")
plt.ylabel("Default Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


interest = df.groupby("Default")["InterestRate"].mean()

interest.plot(kind="bar", figsize=(8, 5))

plt.title("Average Interest Rate by Default Status")
plt.xlabel("Default Status (0 = No Default, 1 = Default)")
plt.ylabel("Average Interest Rate")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


plt.scatter(df["Income"], df["LoanAmount"])

plt.title("Loan Amount vs Income")
plt.xlabel("Income")
plt.ylabel("Loan Amount")
plt.tight_layout()
plt.show()

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Excel Analysis Completed Successfully!")
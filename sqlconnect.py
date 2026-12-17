import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="your_username",
    password="YOUR_PASSWORD",
    database="BankingDB"
)
print("MySQL connected successfully!")

cursor = mydb.cursor()

# Total Customers
cursor.execute("SELECT COUNT(*) FROM BankingData")

result = cursor.fetchone()

print("Total Customers:", result[0])


# Default Analysis
cursor.execute("""
SELECT `Default`, COUNT(*) AS Total_Customers
FROM BankingData
GROUP BY `Default`
""")

result = cursor.fetchall()

for row in result:
    print(row)


# Default Rate Calculate
cursor.execute("""
SELECT ROUND(SUM(`Default`) * 100.0 / COUNT(*), 2)
FROM BankingData
""")

result = cursor.fetchone()

print("Default Rate:", result[0], "%")



# Employment Type Analysis
cursor.execute("""
SELECT EmploymentType,
       COUNT(*) AS Total_Customers,
       SUM(`Default`) AS Default_Customers
FROM BankingData
GROUP BY EmploymentType
ORDER BY Default_Customers DESC
""")

result = cursor.fetchall()

for row in result:
    print(row)


# Education Analysis
cursor.execute("""
SELECT Education,
       COUNT(*) AS Total_Customers,
       SUM(`Default`) AS Default_Customers
FROM BankingData
GROUP BY Education
ORDER BY Default_Customers DESC
""")

result = cursor.fetchall()

for row in result:
    print(row)


# Loan Purpose Analysis
cursor.execute("""
SELECT LoanPurpose,
       COUNT(*) AS Total_Customers,
       SUM(`Default`) AS Default_Customers
FROM BankingData
GROUP BY LoanPurpose
ORDER BY Default_Customers DESC
""")

result = cursor.fetchall()

for row in result:
    print(row)


# Average Income & Loan Amount
cursor.execute("""
SELECT
    ROUND(AVG(Income), 2) AS Average_Income,
    ROUND(AVG(LoanAmount), 2) AS Average_Loan_Amount
FROM BankingData
""")

result = cursor.fetchone()

print("Average Income:", result[0])
print("Average Loan Amount:", result[1])


# Credit Score Anlaysis
cursor.execute("""
SELECT
    CASE
        WHEN CreditScore < 580 THEN 'Poor'
        WHEN CreditScore < 670 THEN 'Fair'
        WHEN CreditScore < 740 THEN 'Good'
        ELSE 'Excellent'
    END AS Credit_Category,
    COUNT(*) AS Total_Customers,
    SUM(`Default`) AS Default_Customers
FROM BankingData
GROUP BY Credit_Category
ORDER BY Default_Customers DESC
""")

result = cursor.fetchall()

for row in result:
    print(row)


# High Risk Customers Analysis
cursor.execute("""
SELECT Loan_ID, Age, Income, LoanAmount,
       CreditScore, InterestRate, `Default`
FROM BankingData
WHERE CreditScore < 580
AND InterestRate > 15
ORDER BY CreditScore ASC
LIMIT 10
""")

result = cursor.fetchall()

for row in result:
    print(row)


# Average Loan Amount by Loan Purpose
cursor.execute("""
SELECT
    LoanPurpose,
    COUNT(*) AS Total_Loans,
    ROUND(AVG(LoanAmount), 2) AS Average_Loan_Amount
FROM BankingData
GROUP BY LoanPurpose
ORDER BY Average_Loan_Amount DESC
""")

result = cursor.fetchall()

for row in result:
    print(row)


cursor.close()
mydb.close()

print("MySQL connection closed successfully!")
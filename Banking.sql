USE BankingDB;

1.Total Customers
SELECT COUNT(*) AS Total_Customers
FROM BankingData;

2.Default vs Non-Default Customers
SELECT `Default`, COUNT(*) AS Total_Customers
FROM BankingData
GROUP BY `Default`;

3.Default Rate Percentage
SELECT ROUND(SUM(`Default`) * 100.0 / COUNT(*), 2)
AS Default_Rate_Percentage
FROM BankingData;

4.Employment Type-wise Default
SELECT EmploymentType,
       COUNT(*) AS Total_Customers,
       SUM(`Default`) AS Default_Customers
FROM BankingData
GROUP BY EmploymentType;

5.Education-wise Default
SELECT Education,
       COUNT(*) AS Total_Customers,
       SUM(`Default`) AS Default_Customers
FROM BankingData
GROUP BY Education;

6.Loan Purpose-wise Default
SELECT LoanPurpose,
       COUNT(*) AS Total_Customers,
       SUM(`Default`) AS Default_Customers
FROM BankingData
GROUP BY LoanPurpose;

7.Average Income and Loan Amount
SELECT ROUND(AVG(Income), 2) AS Average_Income,
       ROUND(AVG(LoanAmount), 2) AS Average_Loan_Amount
FROM BankingData;

8.Credit Score Analysis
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
GROUP BY Credit_Category;

9.High-Risk Customer Analysis
SELECT Loan_ID, Age, Income, LoanAmount,
       CreditScore, InterestRate, `Default`
FROM BankingData
WHERE CreditScore < 580
AND InterestRate > 15
ORDER BY CreditScore ASC
LIMIT 10;

10.Average Loan Amount by Loan Purpose
SELECT LoanPurpose,
       COUNT(*) AS Total_Loans,
       ROUND(AVG(LoanAmount), 2) AS Average_Loan_Amount
FROM BankingData
GROUP BY LoanPurpose
ORDER BY Average_Loan_Amount DESC;
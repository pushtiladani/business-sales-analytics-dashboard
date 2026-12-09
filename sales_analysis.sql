USE business_sales;

-- 1. Overall Business Performance
SELECT
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM superstore;


-- 2. Sales and Profit by Category
SELECT
    Category,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY Category
ORDER BY Total_Sales DESC;


-- 3. Sales and Profit by Region
SELECT
    Region,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY Region
ORDER BY Total_Profit DESC;


-- 4. Top 10 Products by Sales
SELECT
    Product_Name,
    SUM(Sales) AS Total_Sales
FROM superstore
GROUP BY Product_Name
ORDER BY Total_Sales DESC
LIMIT 10;


-- 5. Loss-Making Products
SELECT
    Product_Name,
    SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY Product_Name
HAVING SUM(Profit) < 0
ORDER BY Total_Profit ASC
LIMIT 10;


-- 6. Performance by Customer Segment
SELECT
    Segment,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM superstore
GROUP BY Segment
ORDER BY Total_Sales DESC;


-- 7. Yearly Sales and Profit Trend
SELECT
    YEAR(STR_TO_DATE(Order_Date, '%m/%d/%Y')) AS Year,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY Year
ORDER BY Year;


-- 8. Monthly Sales Trend
SELECT
    MONTHNAME(STR_TO_DATE(Order_Date, '%m/%d/%Y')) AS Month,
    MONTH(STR_TO_DATE(Order_Date, '%m/%d/%Y')) AS Month_Number,
    SUM(Sales) AS Total_Sales
FROM superstore
GROUP BY Month, Month_Number
ORDER BY Month_Number;


-- 9. Discount vs Average Profit
SELECT
    Discount,
    COUNT(*) AS Total_Orders,
    ROUND(AVG(Profit), 2) AS Average_Profit
FROM superstore
GROUP BY Discount
ORDER BY Discount;
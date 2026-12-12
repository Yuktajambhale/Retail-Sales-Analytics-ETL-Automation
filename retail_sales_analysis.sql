CREATE DATABASE retail_sales_db;
USE retail_sales_db;
SELECT DATABASE();
SHOW TABLES;
DESCRIBE sales_data;

# Q1: Find Total Business KPIs

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,
    ROUND(SUM(net_sales), 2) AS total_net_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_data;


# Q2: Find Monthly Sales and Profit

SELECT
    year,
    month,
    month_name,
    ROUND(SUM(net_sales), 2) AS monthly_sales,
    ROUND(SUM(profit), 2) AS monthly_profit
FROM sales_data
GROUP BY year, month, month_name
ORDER BY year, month;

# Q3: Find Total Sales and Profit for Each Year

SELECT
    year,
    ROUND(SUM(net_sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_data
GROUP BY year
ORDER BY year;

# Q4: Find Total Sales and Profit by Product Category

SELECT
    category,
    ROUND(SUM(net_sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_data
GROUP BY category
ORDER BY total_sales DESC;

# Q5: Find Top Performing Product Subcategories

SELECT
    subcategory,
    ROUND(SUM(net_sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_data
GROUP BY subcategory
ORDER BY total_sales DESC;

# Q6: Find Top 10 Products Based on Total Sales

SELECT
    product_id,
    product_name,
    SUM(quantity) AS total_quantity_sold,
    ROUND(SUM(net_sales), 2) AS total_sales
FROM sales_data
GROUP BY product_id, product_name
ORDER BY total_sales DESC
LIMIT 10;

# Q7: Find Total Sales by Shipping State

SELECT
    shipping_state,
    ROUND(SUM(net_sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_data
GROUP BY shipping_state
ORDER BY total_sales DESC;

# Q8: Analyze Sales by Payment Method

SELECT
    payment_method,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(net_sales), 2) AS total_sales
FROM sales_data
GROUP BY payment_method
ORDER BY total_sales DESC;

# Q9: Compare Sales Across Different Sales Channels

SELECT
    sales_channel,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(net_sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_data
GROUP BY sales_channel
ORDER BY total_sales DESC;

# Q10: Find Total Orders by Order Status

SELECT
    order_status,
    COUNT(DISTINCT order_id) AS total_orders
FROM sales_data
GROUP BY order_status
ORDER BY total_orders DESC;

# Q11: Analyze Sales and Profit by Customer Segment

SELECT
    customer_segment,
    COUNT(DISTINCT customer_id) AS total_customers,
    ROUND(SUM(net_sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_data
GROUP BY customer_segment
ORDER BY total_sales DESC;

# Q12: Find Top 10 Customers Based on Total Purchase Amount

SELECT
    customer_id,
    customer_name,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(net_sales), 2) AS total_purchase
FROM sales_data
GROUP BY customer_id, customer_name
ORDER BY total_purchase DESC
LIMIT 10;

# Q13: Calculate Average Order Value

WITH order_sales AS
(
    SELECT
        order_id,
        SUM(net_sales) AS order_amount
    FROM sales_data
    GROUP BY order_id
)

SELECT
    ROUND(AVG(order_amount), 2) AS average_order_value
FROM order_sales;

# Q14: Calculate Profit Margin for Each Product Category

SELECT
    category,
    ROUND(SUM(net_sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(net_sales), 0) * 100,
        2
    ) AS profit_margin_percentage
FROM sales_data
GROUP BY category
ORDER BY profit_margin_percentage DESC;



# Q15: Calculate Month-over-Month Sales Growth Percentage

WITH monthly_sales AS
(
    SELECT
        `year` AS sales_year,
        `month` AS sales_month,
        `year_month` AS sales_period,
        SUM(net_sales) AS total_sales
    FROM sales_data
    GROUP BY
        `year`,
        `month`,
        `year_month`
),

sales_growth AS
(
    SELECT
        sales_year,
        sales_month,
        sales_period,
        total_sales,

        LAG(total_sales) OVER(
            ORDER BY sales_year, sales_month
        ) AS previous_month_sales

    FROM monthly_sales
)

SELECT
    sales_period,
    ROUND(total_sales, 2) AS current_sales,
    ROUND(previous_month_sales, 2) AS previous_sales,

    ROUND(
        (total_sales - previous_month_sales)
        / NULLIF(previous_month_sales, 0) * 100,
        2
    ) AS growth_percentage

FROM sales_growth
ORDER BY sales_year, sales_month;
# Q16: Analyze Sales and Profit Based on Discount Range

SELECT
    CASE
        WHEN discount_pct = 0 THEN 'No Discount'
        WHEN discount_pct <= 10 THEN 'Low Discount'
        WHEN discount_pct <= 20 THEN 'Medium Discount'
        ELSE 'High Discount'
    END AS discount_category,

    COUNT(*) AS total_records,
    ROUND(SUM(net_sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit

FROM sales_data
GROUP BY discount_category
ORDER BY total_sales DESC;

# Q17: Find Customers Who Have Placed Multiple Orders

SELECT
    customer_id,
    customer_name,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(net_sales), 2) AS total_purchase
FROM sales_data
GROUP BY customer_id, customer_name
HAVING COUNT(DISTINCT order_id) > 1
ORDER BY total_orders DESC;

# Q18: Find Top 10 Most Profitable Products

SELECT
    product_id,
    product_name,
    SUM(quantity) AS total_quantity_sold,
    ROUND(SUM(net_sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_data
GROUP BY
    product_id,
    product_name
ORDER BY total_profit DESC
LIMIT 10;

# Q19: Find Products Having Negative Profit

SELECT
    product_id,
    product_name,
    ROUND(SUM(net_sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_data
GROUP BY product_id, product_name
HAVING SUM(profit) < 0
ORDER BY total_profit;

# Q20: Calculate Average Discount Percentage by Category

SELECT
    category,
    ROUND(AVG(discount_pct), 2) AS average_discount,
    ROUND(SUM(discount_amount), 2) AS total_discount
FROM sales_data
GROUP BY category
ORDER BY average_discount DESC;

# Q21: Calculate Customer Lifetime Value (CLV)

SELECT
    customer_id,
    customer_name,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(net_sales), 2) AS customer_lifetime_value
FROM sales_data
GROUP BY customer_id, customer_name
ORDER BY customer_lifetime_value DESC
LIMIT 10;

# Q22: Find the Month with the Highest Revenue

SELECT
    `year`,
    `month`,
    month_name,
    ROUND(SUM(net_sales), 2) AS total_sales
FROM sales_data
GROUP BY `year`, `month`, month_name
ORDER BY total_sales DESC
LIMIT 1;

# Q23: Calculate Sales Contribution Percentage by Category

WITH category_sales AS
(
    SELECT
        category,
        SUM(net_sales) AS total_sales
    FROM sales_data
    GROUP BY category
)

SELECT
    category,
    ROUND(total_sales, 2) AS category_sales,
    ROUND(
        total_sales / SUM(total_sales) OVER() * 100,
        2
    ) AS sales_contribution_percentage
FROM category_sales
ORDER BY sales_contribution_percentage DESC;



# Q24: Calculate Running Total of Monthly Sales

WITH monthly_sales AS
(
    SELECT
        `year` AS sales_year,
        `month` AS sales_month,
        SUM(net_sales) AS total_sales
    FROM sales_data
    GROUP BY `year`, `month`
)

SELECT
    sales_year,
    sales_month,
    ROUND(total_sales, 2) AS monthly_sales,

    ROUND(
        SUM(total_sales) OVER(
            ORDER BY sales_year, sales_month
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ),
        2
    ) AS running_total

FROM monthly_sales
ORDER BY sales_year, sales_month;

# Q25: Find Top 5 States by Profit

SELECT
    shipping_state,
    ROUND(SUM(net_sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_data
GROUP BY shipping_state
ORDER BY total_profit DESC
LIMIT 5;

USE retail_sales_db;

SHOW TABLES;

SELECT COUNT(*) FROM sales_data;


SELECT COUNT(*) FROM sales_data_backup;

USE retail_sales_db;

SELECT COUNT(*) AS total_records
FROM sales_data;
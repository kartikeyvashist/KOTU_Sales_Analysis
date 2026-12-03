-- Q2. Total sales revenue for Noida, Gurgaon and Faridabad

SELECT
    branch_name,
    SUM(total_sales_amount) AS total_sales
FROM sales
WHERE branch_name IN ('Noida', 'Gurgaon', 'Faridabad')
GROUP BY branch_name
ORDER BY total_sales DESC;
-- Q1. Top 10 SKUs by total quantity sold across all branches

SELECT
    sku,
    item_name,
    category_name,
    SUM(quantity_sold) AS total_quantity
FROM sales
GROUP BY sku, item_name, category_name
ORDER BY total_quantity DESC, sku
LIMIT 10;
SELECT
    COUNT(*)                AS row_count,
    COUNT(DISTINCT sku)     AS unique_skus,
    SUM(quantity_sold)      AS total_quantity,
    SUM(total_sales_amount) AS total_sales
FROM sales;

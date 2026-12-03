-- Q3. Best-selling colour in each category (excluding N/A)
-- "Best-selling" = highest total quantity sold.

WITH colour_totals AS (
    SELECT
        category_name,
        color,
        SUM(quantity_sold) AS total_quantity
    FROM sales
    WHERE color <> 'N/A'
    GROUP BY category_name, color
),
ranked AS (
    SELECT
        category_name,
        color,
        total_quantity,
        RANK() OVER (PARTITION BY category_name ORDER BY total_quantity DESC) AS colour_rank
    FROM colour_totals
)
SELECT
    category_name,
    color,
    total_quantity
FROM ranked
WHERE colour_rank = 1
ORDER BY category_name;
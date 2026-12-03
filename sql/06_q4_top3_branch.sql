-- Q4. Top 3 selling items in each branch (by quantity)

WITH ranked AS (
    SELECT
        branch_name,
        sku,
        item_name,
        quantity_sold,
        RANK() OVER (PARTITION BY branch_name ORDER BY quantity_sold DESC) AS item_rank
    FROM sales
)
SELECT
    branch_name,
    item_rank,
    sku,
    item_name,
    quantity_sold
FROM ranked
WHERE item_rank <= 3
ORDER BY branch_name, item_rank;
-- Table for the cleaned KOTU sales data.
-- Grain: one row = one SKU's sales in one branch.

DROP TABLE IF EXISTS sales;

CREATE TABLE sales (
    sku                 TEXT           NOT NULL,
    item_name           TEXT           NOT NULL,
    color               TEXT           NOT NULL,
    unit                TEXT           NOT NULL,
    category_id         TEXT           NOT NULL,
    category_name       TEXT           NOT NULL,
    quantity_sold       INTEGER        NOT NULL CHECK (quantity_sold > 0),
    total_sales_amount  NUMERIC(12, 2) NOT NULL CHECK (total_sales_amount >= 0),
    branch_name         TEXT           NOT NULL,
    PRIMARY KEY (sku, branch_name)
);
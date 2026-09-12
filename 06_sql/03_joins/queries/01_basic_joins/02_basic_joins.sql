-- ================================================
-- File: basic_joins_2.sql
-- Database: PracticeDB
-- Topics: JOIN, WHERE, HAVING, CONDITIONS, AGGREGATION, GROUP BY, ORDER BY
-- ================================================

-- Creating two related tables

CREATE TABLE Categories (
    category_id INTEGER PRIMARY KEY,
    category_name TEXT,
    description TEXT
);

CREATE TABLE Products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    price NUMERIC(10,2),
    stock INTEGER,
    category_id INTEGER REFERENCES Categories(category_id)
);

-- Insert 4 categories of your choice
INSERT INTO Categories VALUES
(1, 'Food', 'Groceries'),
(2, 'Gadgets', 'Home Appliances, Phones'),
(3, 'furniture', 'Supportive Materials E.G. Chairs, Beds'),
(4, 'Attire', 'Clothes');

-- Insert 7 products assigned to categories
INSERT INTO Products VALUES
(1, 'Jean Trouser', 80, 30, 4 ),
(2, 'Pizza', 26, 12, 1),
(3, 'T-Shirt', 40, 67, 4),
(4, 'Sofa', 1600, 28, 3),
(5, 'Bed', 2200, 32, 3),
(6, 'TV', 1200, 45, 2),
(7, 'Iphone 17 Pro Max', 2800, 50, 2);

-- Writing these queries:

-- 1. Get product name and its category name
SELECT product_name, category_name FROM Products
JOIN Categories
ON Products.category_id = Categories.category_id;

-- 2. Get product name, category name
--    and description
SELECT product_name, category_name, description FROM Products
JOIN Categories
ON Products.category_id = Categories.category_id;

-- 3. Get only products in one specific category
-- Hint: JOIN then WHERE
SELECT product_name FROM Products
JOIN Categories
ON Products.category_id = Categories.category_id
WHERE category_name = 'Attire';

-- 4. Get products where price is above 500
--    with their category name
SELECT product_name FROM Products
JOIN Categories
ON Products.category_id = Categories.category_id
WHERE price > 500;

-- 5. Get product name, category name
--    ordered by price highest to lowest
SELECT product_name, category_name FROM Products
JOIN Categories
ON Products.category_id = Categories.category_id
ORDER BY price DESC;

-- 6. Total stock per category
-- Hint: JOIN then GROUP BY, SUM
SELECT category_name, SUM(stock) AS total_stock_per_category
FROM Products
JOIN Categories
ON Products.category_id = Categories.category_id
GROUP BY category_name;

-- 7. Most expensive product per category
-- Hint: JOIN, GROUP BY, MAX
SELECT category_name, MAX(price) AS total_stock_per_category
FROM Products
JOIN Categories
ON Products.category_id = Categories.category_id
GROUP BY category_name;

-- 8. Categories where total stock
--    is below 20
-- Hint: JOIN, GROUP BY, HAVING
SELECT category_name, SUM(stock) AS total_stock_per_category
FROM Products
JOIN Categories
ON Products.category_id = Categories.category_id
GROUP BY category_name
HAVING SUM(stock) < 20;
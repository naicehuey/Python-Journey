-- ================================================
-- File: multi_table_joins.sql
-- Database: PracticeDB
-- Topics: MULTIPLE TABLES, GROUP BY,
--         ORDER BY, WHERE, HAVING
-- ================================================

CREATE TABLE Customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    city TEXT
);

CREATE TABLE Products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    price NUMERIC(10,2),
    category TEXT
);

CREATE TABLE Orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER REFERENCES Customers(customer_id),
    product_id INTEGER REFERENCES Products(product_id),
    quantity INTEGER,
    order_date DATE,
    status TEXT
);

INSERT INTO Customers VALUES
(1, 'Clark', 'Metropolis'),
(2, 'Bruce', 'Gotham'),
(3, 'Peter', 'New York'),
(4, 'Diana', 'Themyscira');

INSERT INTO Products VALUES
(1, 'Batarang', 150.00, 'Weaponry'),
(2, 'Web Fluid', 29.99, 'Consumables'),
(3, 'Lasso of Truth', 5000.00, 'Artifacts'),
(4, 'Kryptonite Ring', 999.99, 'Accessories'),
(5, 'Red Cape', 45.50, 'Apparel');

INSERT INTO Orders VALUES
(1, 2, 1, 50, '2026-09-01', 'Delivered'),
(2, 3, 2, 10, '2026-09-03', 'Shipped'),
(3, 4, 3, 1, '2026-09-05', 'Delivered'),
(4, 2, 4, 1, '2026-09-06', 'Processing'),
(5, 1, 5, 3, '2026-09-07', 'Delivered'),
(6, 3, 5, 1, '2026-09-08', 'Cancelled'),
(7, 4, 1, 2, '2026-09-09', 'Shipped');

-- 1. Get customer name and product they ordered
SELECT * FROM Customers
JOIN Orders ON Orders.customer_id = Customers.customer_id
JOIN Products ON Orders.product_id = Products.product_id;

-- 2. Get customer name, product name and quantity
SELECT customer_name, product_name, quantity
FROM Customers
JOIN Orders ON Orders.customer_id = Customers.customer_id
JOIN Products ON Orders.product_id = Products.product_id;

-- 3. Get customer name, product name,
--    quantity and total cost
SELECT customer_name, product_name, quantity,
    quantity * price AS total_cost
FROM Customers
JOIN Orders ON Orders.customer_id = Customers.customer_id
JOIN Products ON Orders.product_id = Products.product_id;

-- 4. Get only Shipped orders
SELECT customer_name, product_name
FROM Customers
JOIN Orders ON Orders.customer_id = Customers.customer_id
JOIN Products ON Orders.product_id = Products.product_id
WHERE status = 'Shipped';

-- 5. Total amount spent per customer
SELECT customer_name,
    SUM(quantity * price) AS total_spent
FROM Customers
JOIN Orders ON Orders.customer_id = Customers.customer_id
JOIN Products ON Orders.product_id = Products.product_id
GROUP BY customer_name;

-- 6. Most popular product by total quantity ordered
SELECT product_name, SUM(quantity) AS total_quantity
FROM Customers
JOIN Orders ON Orders.customer_id = Customers.customer_id
JOIN Products ON Orders.product_id = Products.product_id
GROUP BY product_name
ORDER BY SUM(quantity) DESC;

-- 7. Customers who spent more than 200
SELECT customer_name,
    SUM(quantity * price) AS total_spent
FROM Customers
JOIN Orders ON Orders.customer_id = Customers.customer_id
JOIN Products ON Orders.product_id = Products.product_id
GROUP BY customer_name
HAVING SUM(quantity * price) >= 200;

-- 8. Total revenue per product category
SELECT category,                       
    SUM(price * quantity) AS total_revenue
FROM Customers
JOIN Orders ON Orders.customer_id = Customers.customer_id
JOIN Products ON Orders.product_id = Products.product_id
GROUP BY category;
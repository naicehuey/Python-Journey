# SQL Aggregations — PracticeDB

Aggregation practice scripts built using
fresh tables in PostgreSQL. Two focused files
covering aggregate functions and GROUP BY
with HAVING.

## Files

### aggregate_functions.sql
Aggregate function practice using a Sales table.

**Table:** Sales
- sale_id, salesperson, product, amount,
  region, sale_date

**What I Practiced:**
- `COUNT(*)` — count total number of rows
- `COUNT` with `WHERE` — count filtered rows
- `SUM` — total of all values
- `AVG` — average of all values
- `MAX` — highest single value
- `MIN` — lowest single value
- Combining multiple aggregates in one query
- `GROUP BY` with `SUM` — total per group
- `GROUP BY` with `AVG` — average per group
- `HAVING` — filtering after GROUP BY

---

### group_by.sql
GROUP BY and HAVING practice using
an Orders table.

**Table:** Orders
- order_id, customer_name, product_category,
  quantity, price, order_date, status

**What I Practiced:**
- `SUM(quantity)` per category with GROUP BY
- `SUM(quantity * price)` for total revenue
- `COUNT` orders per status
- `AVG(price)` per category
- `HAVING SUM` — categories above quantity threshold
- `HAVING AVG` — categories above price threshold
- `MAX` per category with GROUP BY
- `WHERE + GROUP BY` — filter then group
- `WHERE status + GROUP BY` — completed orders only
- Multiple aggregates in one query

---

## Key Concepts Learned

### The Difference Between WHERE and HAVING

```sql
-- WHERE filters BEFORE grouping — individual rows
SELECT category, COUNT(*)
FROM Orders
WHERE price > 500        -- removes rows first
GROUP BY category;

-- HAVING filters AFTER grouping — grouped results
SELECT category, COUNT(*)
FROM Orders
GROUP BY category
HAVING COUNT(*) > 2;     -- filters groups after
```

**Rule:**
- `WHERE` → filters individual rows
- `HAVING` → filters grouped results
- `WHERE` always comes before `GROUP BY`
- `HAVING` always comes after `GROUP BY`

---

### Always GROUP BY What You SELECT

```sql
-- Wrong — category in SELECT but no GROUP BY!
SELECT category, SUM(quantity)
FROM Orders;

-- Correct — GROUP BY matches SELECT column
SELECT category, SUM(quantity)
FROM Orders
GROUP BY category;
```

**Rule:**
Any non-aggregate column in SELECT
must appear in GROUP BY.

---

### Combining Multiple Aggregates

```sql
-- You can get COUNT, SUM and AVG in one query!
SELECT
    COUNT(*) AS total_orders,
    SUM(quantity * price) AS total_revenue,
    AVG(price) AS average_price
FROM Orders;
```

---

### Revenue vs Price

```sql
-- Wrong — price per unit only
SUM(price) AS total_revenue

-- Correct — units sold times price per unit
SUM(quantity * price) AS total_revenue
```

**Rule:**
Revenue always includes quantity.
Price alone is just the unit cost.

## Database: PracticeDB
## Tool: PostgreSQL / pgAdmin
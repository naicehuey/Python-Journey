# SQL Joins — PracticeDB

JOIN practice scripts built using fresh tables
in PostgreSQL. Four focused files covering
basic two-table JOINs all the way up to
four table JOINs with aggregations.

## Files

### 01_basic_joins.sql
Basic JOIN practice using Departments
and Special Employees tables.

**Tables:** Departments + Special_Employees

**What I Practiced:**
- Basic `JOIN ... ON` between two tables
- `WHERE` after JOIN to filter results
- `ORDER BY` after JOIN to sort results
- `COUNT` with `GROUP BY` after JOIN
- `AVG` with `HAVING` after JOIN

---

### 02_basic_joins.sql
Second basic JOIN practice using
Categories and Products tables.

**Tables:** Categories + Products

**What I Practiced:**
- JOIN with specific column SELECT
- JOIN + WHERE for category filtering
- JOIN + WHERE for price filtering
- JOIN + ORDER BY for price sorting
- JOIN + GROUP BY + SUM for stock totals
- JOIN + GROUP BY + MAX for highest price
- JOIN + GROUP BY + HAVING for stock limits

---

### 01_multi_table_joins.sql
Three table JOIN practice using a
superhero themed shop — Customers,
Products and Orders.

**Tables:** Customers + Products + Orders

**What I Practiced:**
- Chaining two JOINs for three tables
- Calculating total cost — `quantity * price`
- Filtering by order status with WHERE
- `SUM(quantity * price)` for real revenue
- `GROUP BY` with `ORDER BY` combined
- `HAVING` on calculated revenue totals
- `GROUP BY category` for category totals

**Key Learning:**
Always use `quantity * price` for revenue —
not just `price` alone. Price is per unit,
revenue is units sold times price.

---

### 02_multi_table_joins.sql
Four table JOIN practice using a
Marvel/DC school system — Students,
Teachers, Courses and Enrollments.

**Tables:** Students + Teachers +
           Courses + Enrollments

**What I Practiced:**
- Chaining three JOINs for four tables
- Enrollments as a junction table —
  same concept as Appointments in HospitalDB
- `WHERE grade IN` for grade filtering
- `COUNT` students per course
- `COUNT` courses per teacher
- `HAVING COUNT > 1` for multi-enrolments
- `SUM(credits)` for total credits
- `ORDER BY COUNT DESC` for rankings

**Key Learning:**
Four table JOINs follow the same pattern
as two table JOINs — just keep chaining.
Each JOIN needs its own ON condition linking
the correct foreign key to primary key.

---

## The Golden Rules For JOINs

### Rule 1 — Always link the right keys
```sql
ON left_table.foreign_key = right_table.primary_key
```

### Rule 2 — Tables needed = JOINs + 1
```sql
2 tables = 1 JOIN
3 tables = 2 JOINs
4 tables = 3 JOINs
```

### Rule 3 — WHERE before GROUP BY
```sql
FROM table
JOIN ...
WHERE condition      -- filter first
GROUP BY column      -- then group
HAVING condition     -- then filter groups
```

### Rule 4 — Use quantity * price for revenue
```sql
SUM(quantity * price) AS total_revenue
-- Not SUM(price) alone!
```

## Database: PracticeDB
## Tool: PostgreSQL / pgAdmin
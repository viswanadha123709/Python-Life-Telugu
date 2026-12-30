# SQL Beginner Manual — Theory & Hands-On (Part 2)

## About This Directory

This directory is part of **Day 24 (MySQL Part-2)** and covers core **SQL theory** alongside a runnable MySQL script:

- **`README.md`** (this file) — Beginner-friendly SQL theory manual.
- **[sample_queries.sql](./sample_queries.sql)** — Complete hands-on script demonstrating `CREATE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE`, `ALTER`, Aggregates, `GROUP BY`, `HAVING`, and `JOIN`s on a sample `college_db` database.

> If you have not installed MySQL yet, start with [Day_23(my_sql_part-1)](../Day_23(my_sql_part-1)/README.md).

---

# 1. Relational Database Theory & Keys

In a relational database (RDBMS), tables connect to each other using **keys** instead of repeating the same data everywhere.

### Types of Keys

| Key Type | Purpose | Example |
|---|---|---|
| **Primary Key (PK)** | Uniquely identifies every row in a table. Cannot be `NULL` or duplicated. | `student_id` in `students` |
| **Candidate Key** | Any column (or set of columns) that could uniquely identify a row. | `student_id`, `email` |
| **Unique Key** | Prevents duplicate values in a column (unlike PK, may allow `NULL`). | `email` in `students` |
| **Foreign Key (FK)** | A column that points to the Primary Key of another table to create a relationship. | `students.course_id` → `courses.course_id` |
| **Composite Key** | A Primary Key formed from **two or more** columns combined. | `(student_id, course_id)` in an `enrollments` table |

### Example Relationship (One-to-Many)

One **course** can have many **students**, and each **student** belongs to one course:

```text
+-----------------------+              +----------------------------+
|       courses         |              |          students          |
+-----------------------+              +----------------------------+
| PK  course_id         | 1 -------- * | PK  student_id             |
|     course_name       |              |     full_name              |
|     duration_months   |              |     email (UNIQUE)         |
|     fee               |              |     age                    |
+-----------------------+              |     city                   |
                                       |     marks                  |
                                       | FK  course_id              |
                                       +----------------------------+
```

---

# 2. Normalization Basics (1NF, 2NF, 3NF)

**Normalization** is the process of organizing tables to reduce **data redundancy** (repeated values) and prevent update/insert/delete anomalies.

| Normal Form | Simple Rule |
|---|---|
| **1NF (First Normal Form)** | Every cell holds a **single atomic value** (no comma-separated lists like `'Python, SQL'` in one cell). |
| **2NF (Second Normal Form)** | Must be in 1NF, and every non-key column depends on the **entire** primary key (matters for composite keys). |
| **3NF (Third Normal Form)** | Must be in 2NF, and non-key columns should **not** depend on other non-key columns (e.g., store `course_name` and `fee` in `courses`, not repeated in every `students` row). |

---

# 3. CRUD Operations

Every data-driven application relies on four core operations called **CRUD**:

| Letter | Operation | SQL Command | Category |
|---|---|---|---|
| **C** | Create (add new row) | `INSERT INTO` | DML |
| **R** | Read (fetch rows) | `SELECT` | DQL |
| **U** | Update (edit existing row) | `UPDATE ... SET ... WHERE` | DML |
| **D** | Delete (remove row) | `DELETE FROM ... WHERE` | DML |

> **Golden Rule:** Always include a `WHERE` clause when running `UPDATE` or `DELETE`! Without `WHERE`, **every single row** in the table will be modified or deleted.

---

# 4. Filtering, Sorting & Limiting

### Common `WHERE` Operators

| Operator | Meaning | Example |
|---|---|---|
| `=`, `!=` / `<>` | Equal / Not equal | `city = 'Hyderabad'` |
| `>`, `<`, `>=`, `<=` | Comparisons | `marks >= 80` |
| `AND`, `OR`, `NOT` | Combine conditions | `city = 'Hyderabad' AND marks >= 75` |
| `BETWEEN a AND b` | Inclusive range | `marks BETWEEN 70 AND 90` |
| `IN (...)` | Match any value in a list | `city IN ('Hyderabad', 'Chennai')` |
| `LIKE` | Pattern match (`%` = any chars, `_` = 1 char) | `full_name LIKE 'A%'` |
| `IS NULL` / `IS NOT NULL` | Check missing values | `course_id IS NULL` |

### Sorting & Limiting

- `ORDER BY marks DESC` — sorts highest to lowest (`ASC` is lowest to highest, the default).
- `LIMIT 3` — returns only the first 3 rows.
- `DISTINCT` — removes duplicate values in the result.

---

# 5. Aggregate Functions, `GROUP BY`, and `HAVING`

Aggregate functions summarize multiple rows into a single value:

| Function | Returns |
|---|---|
| `COUNT(*)` | Total number of rows |
| `SUM(col)` | Total sum of numeric column |
| `AVG(col)` | Average value |
| `MIN(col)` | Smallest value |
| `MAX(col)` | Largest value |

### `WHERE` vs. `HAVING`

- **`WHERE`** filters **individual rows** *before* grouping.
- **`HAVING`** filters **grouped results** *after* `GROUP BY`.

```sql
SELECT city, COUNT(*) AS student_count, ROUND(AVG(marks), 2) AS avg_marks
FROM students
WHERE marks >= 50
GROUP BY city
HAVING COUNT(*) >= 2;
```

### Logical SQL Execution Order

Even though you *write* `SELECT` first, MySQL logically *processes* a query in this order:

```text
1. FROM / JOIN   (pick & combine tables)
2. WHERE         (filter individual rows)
3. GROUP BY      (group rows)
4. HAVING        (filter groups)
5. SELECT        (choose columns & aliases)
6. DISTINCT      (remove duplicate rows)
7. ORDER BY      (sort output)
8. LIMIT         (restrict number of rows)
```

---

# 6. Understanding SQL `JOIN`s

A `JOIN` combines rows from two tables based on a related column (usually Primary Key ↔ Foreign Key).

```text
  INNER JOIN               LEFT JOIN               RIGHT JOIN
  (matching only)          (all left + matches)    (matches + all right)

    (   [#]   )              ([#][#]   )             (   [#][#])
  courses  students        courses  students       courses  students
```

| Join Type | What It Returns |
|---|---|
| `INNER JOIN` | Only rows that have matching values in **both** tables. |
| `LEFT JOIN` | **All** rows from the left table, plus matching rows from the right (or `NULL` if no match). |
| `RIGHT JOIN` | **All** rows from the right table, plus matching rows from the left (or `NULL` if no match). |

*(Note: MySQL does not have a built-in `FULL OUTER JOIN` keyword, though you can achieve it by combining `LEFT JOIN` and `RIGHT JOIN` with `UNION`.)*

---

# 7. `DELETE` vs. `TRUNCATE` vs. `DROP`

| Command | Removes Rows? | Removes Table? | `WHERE` Allowed? | Category |
|---|---|---|---|---|
| `DELETE` | Yes (selected or all) | No | Yes | DML |
| `TRUNCATE` | Yes (all rows, resets `AUTO_INCREMENT`) | No | No | DDL |
| `DROP` | Yes (all rows) | **Yes** (structure gone) | No | DDL |

---

# 8. Transactions & ACID Basics

A **transaction** groups multiple SQL statements into a single all-or-nothing unit (for example, deducting money from Account A and adding it to Account B):

```sql
START TRANSACTION;
-- Statement 1
-- Statement 2
COMMIT;     -- Save all changes permanently
-- OR: ROLLBACK;  -- Undo all changes if something fails
```

Reliable databases guarantee **ACID** properties:
- **A — Atomicity:** All statements succeed together, or none do.
- **C — Consistency:** Data stays valid according to all rules and constraints.
- **I — Isolation:** Concurrent transactions do not interfere with each other.
- **D — Durability:** Once committed, changes survive crashes or restarts.

---

# 9. How to Run `sample_queries.sql`

### Option A: MySQL Workbench (GUI)

1. Open **MySQL Workbench** and connect to your local server.
2. Go to **File → Open SQL Script...** and select `sample_queries.sql`.
3. Click the **Lightning icon** (or press **`Ctrl + Shift + Enter`**) to run the whole script, or highlight individual queries and press **`Ctrl + Enter`** to run them one by one.

### Option B: MySQL CLI (Terminal)

```bash
mysql -u root -p < "Day_24(my_sql_part-2)/sample_queries.sql"
```

### What `sample_queries.sql` Covers

1. Creates the `college_db` database and switches into it.
2. Creates two related tables: `courses` and `students` (with `PRIMARY KEY`, `AUTO_INCREMENT`, `UNIQUE`, `NOT NULL`, `CHECK`, `DEFAULT`, and `FOREIGN KEY`).
3. Inserts sample courses and students (single and multi-row inserts).
4. Runs `SELECT` queries with `WHERE`, `AND`/`OR`, `BETWEEN`, `IN`, `LIKE`, `DISTINCT`, `ORDER BY`, and `LIMIT`.
5. Modifies schema using `ALTER TABLE` (`ADD COLUMN`).
6. Updates records safely using `UPDATE ... WHERE student_id = ...`.
7. Calculates summaries with `COUNT`, `AVG`, `MIN`, `MAX`, `GROUP BY`, and `HAVING`.
8. Combines `courses` and `students` with `INNER JOIN` and `LEFT JOIN` (showing a course with zero enrolled students).
9. Deletes a record safely using `DELETE ... WHERE student_id = ...`.
10. Keeps cleanup (`DROP TABLE` / `DROP DATABASE`) commented out at the bottom so you can safely experiment.

---

# 10. Learning Outcome

After completing Day 24, you will understand:
- Relational database theory, keys, and normalization (1NF–3NF).
- Full CRUD workflows (`CREATE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE`) and `ALTER TABLE`.
- Filtering, sorting, limiting, aggregate functions, `GROUP BY`, and `HAVING`.
- Combining related tables with `INNER JOIN` and `LEFT JOIN`.
- How `DELETE`, `TRUNCATE`, `DROP`, and ACID transactions work in MySQL.

# SQL Beginner Manual (Part 1)

## About This Manual

This beginner manual introduces **SQL (Structured Query Language)** and **MySQL** fundamentals in plain, easy-to-follow language. It pairs with the [MySQL Installation & Setup Guide](./README.md).

---

# 1. What is a Database?

A **database** is an organized collection of data stored electronically so it can be searched, updated, and managed easily.

Examples of everyday data stored in databases:
- User accounts and login details
- Product catalogs and shopping orders
- Student records, marks, and attendance
- Bank transactions

### Database vs. DBMS vs. RDBMS

| Term | Meaning | Examples |
|---|---|---|
| **Database** | The organized data itself | `school_db`, `ecommerce_db` |
| **DBMS** | Software used to manage a database | File-based & NoSQL/SQL systems |
| **RDBMS** | Relational DBMS — stores data in connected **tables** (rows & columns) | **MySQL**, PostgreSQL, Oracle, SQL Server |

---

# 2. What is SQL?

**SQL (Structured Query Language)** is the standard language used to talk to relational databases.

With SQL you can:
- Create databases and tables
- Insert new records
- Read and filter data
- Update existing records
- Delete unwanted records
- Combine data across multiple tables
- Control user permissions

> **Good to know:** SQL keywords are **case-insensitive** (`SELECT` and `select` work the same), but writing keywords in **UPPERCASE** and table/column names in **lowercase** is a widely followed best practice for readability.

---

# 3. Tables, Rows, and Columns

In MySQL, data is stored in tables — similar to a spreadsheet:

```text
Table: students
+------------+---------------+-----+-------------+
| student_id | name          | age | department  |   <-- Columns (Fields)
+------------+---------------+-----+-------------+
| 1          | Ananya Rao    | 20  | CSE         |   <-- Row (Record)
| 2          | Rahul Verma   | 21  | ECE         |   <-- Row (Record)
| 3          | Karthik Nair  | 19  | IT          |   <-- Row (Record)
+------------+---------------+-----+-------------+
```

- **Table** — a named collection of related records (e.g., `students`).
- **Column (Field / Attribute)** — defines one piece of information (e.g., `name`, `age`) and its **data type**.
- **Row (Record / Tuple)** — one complete entry in the table (e.g., Ananya Rao's details).

---

# 4. The 5 Sub-Languages of SQL

SQL commands are grouped into five categories based on what they do:

| Category | Full Name | Purpose | Common Commands |
|---|---|---|---|
| **DDL** | Data Definition Language | Define or change database/table structure | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` |
| **DML** | Data Manipulation Language | Insert, update, or delete rows | `INSERT`, `UPDATE`, `DELETE` |
| **DQL** | Data Query Language | Read and retrieve data | `SELECT` |
| **DCL** | Data Control Language | Manage user access & permissions | `GRANT`, `REVOKE` |
| **TCL** | Transaction Control Language | Save or undo groups of changes | `COMMIT`, `ROLLBACK`, `SAVEPOINT` |

---

# 5. Common MySQL Data Types

Every column in a table must declare the type of data it holds.

### Numeric Types

| Type | Use For | Example |
|---|---|---|
| `INT` | Whole numbers | `21`, `1005` |
| `BIGINT` | Very large whole numbers | Phone IDs, big counters |
| `DECIMAL(p, s)` | Exact decimals (best for money/marks) | `DECIMAL(10, 2)` → `4999.50` |
| `FLOAT` / `DOUBLE` | Approximate decimals (scientific values) | `3.14159` |

### Text / String Types

| Type | Use For | Example |
|---|---|---|
| `CHAR(n)` | Fixed-length short strings | `CHAR(2)` → `'IN'` |
| `VARCHAR(n)` | Variable-length strings (most common) | `VARCHAR(100)` → `'Ananya Rao'` |
| `TEXT` | Long text (descriptions, articles) | Product descriptions |

### Date & Time Types

| Type | Format | Example |
|---|---|---|
| `DATE` | `YYYY-MM-DD` | `'2026-12-30'` |
| `TIME` | `HH:MM:SS` | `'14:30:00'` |
| `DATETIME` | `YYYY-MM-DD HH:MM:SS` | `'2026-12-30 14:30:00'` |
| `TIMESTAMP` | Date + time (UTC-aware) | Created/updated timestamps |

### Other Useful Types

| Type | Purpose |
|---|---|
| `BOOLEAN` | True/False (stored as `TINYINT(1)`: `1` or `0` in MySQL) |
| `ENUM('a', 'b')` | Restricts value to a predefined list |

---

# 6. Essential SQL Constraints

Constraints are **rules** placed on columns to protect data quality and prevent invalid entries:

| Constraint | Purpose |
|---|---|
| `PRIMARY KEY` | Uniquely identifies every row in a table (must be unique and not `NULL`). |
| `FOREIGN KEY` | Links a column to a `PRIMARY KEY` in another table. |
| `NOT NULL` | Column cannot be left empty. |
| `UNIQUE` | No two rows can share the same value (e.g., `email`). |
| `DEFAULT value` | Automatically fills a value if none is provided. |
| `CHECK (condition)` | Ensures values satisfy a rule (e.g., `age >= 16`). |
| `AUTO_INCREMENT` | MySQL-specific: automatically generates the next integer ID (`1, 2, 3...`). |

---

# 7. Basic SQL Syntax Rules

1. End every SQL statement with a semicolon (`;`).
2. Wrap text and date values in single quotes: `'Ananya Rao'`, `'2026-08-01'`.
3. Do **not** wrap numbers in quotes: `21`, `95.5`.
4. Single-line comment: `-- This is a comment`
5. Multi-line comment: `/* This spans multiple lines */`
6. `NULL` means **missing / unknown** — it is NOT the same as `0` or `''` (empty string). Always check with `IS NULL` or `IS NOT NULL` (never `= NULL`).

---

# 8. Your First 6 SQL Statements

```sql
-- 1. Create a database
CREATE DATABASE college_db;

-- 2. Select the database to use
USE college_db;

-- 3. Create a table
CREATE TABLE students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    age INT CHECK (age >= 16)
);

-- 4. Insert a row
INSERT INTO students (name, email, age)
VALUES ('Ananya Rao', 'ananya@example.com', 20);

-- 5. Read rows
SELECT * FROM students;

-- 6. Inspect table structure
DESCRIBE students;
```

---

# 9. What Comes Next?

In **Day 24 (`Day_24(my_sql_part-2)`)**, you will explore:
- Deeper SQL theory (Keys, Normalization, CRUD, Aggregates, `GROUP BY`, `JOIN`s, Transactions)
- A complete hands-on `.sql` script that creates tables, inserts records, queries, updates, deletes, alters, and joins tables!

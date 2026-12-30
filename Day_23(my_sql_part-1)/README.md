# MySQL Installation & Setup Guide (Part 1)

## About This Guide

This guide is part of **Day 23 (MySQL Part-1)** and walks you step-by-step through installing **MySQL Server** and **MySQL Workbench**, verifying the installation, connecting to your local database server, and running your first commands.

For SQL fundamentals and beginner syntax, see [SQL_BEGINNER_MANUAL.md](./SQL_BEGINNER_MANUAL.md) in this folder.

---

# 1. What Are You Installing?

When working with MySQL locally, you normally use two tools together:

| Tool | Purpose |
|---|---|
| **MySQL Server** | The background database engine that stores data and executes SQL queries. |
| **MySQL Workbench** | A graphical interface (GUI) for writing queries, viewing tables, and managing databases. |
| **MySQL Shell / CLI (`mysql`)** | The command-line tool for running SQL directly from your terminal. |

---

# 2. Installing MySQL on Windows

### Step 1: Download the Installer

1. Visit the official MySQL downloads page: https://dev.mysql.com/downloads/installer/
2. Choose the **Windows (x86, 32-bit), MSI Installer** (pick the larger offline installer if you want everything bundled).
3. On the login prompt page, click **"No thanks, just start my download."**

### Step 2: Run the Setup Wizard

1. Double-click the downloaded `.msi` file.
2. Under **Choosing a Setup Type**, select **Full** (or **Custom** and pick *MySQL Server* + *MySQL Workbench*).
3. Click **Execute** to install the selected products and wait for all green checkmarks.

### Step 3: Configure MySQL Server

1. **Type and Networking:** Keep the defaults (`Development Computer`, TCP/IP Port **`3306`**).
2. **Authentication Method:** Choose **Use Strong Password Encryption**.
3. **Accounts and Roles:** Set a **Root Password** and write it down somewhere safe (you will need it every time you connect).
4. **Windows Service:** Keep **Configure MySQL Server as a Windows Service** checked and **Start the MySQL Server at System Startup** enabled.
5. Click **Execute** to apply the configuration, then click **Finish**.

### Step 4: Add MySQL to Windows PATH (Optional, Recommended for CLI)

To run `mysql` from PowerShell or Command Prompt:

1. Press `Win`, search **Edit the system environment variables**, and open it.
2. Click **Environment Variables...**
3. Under **System variables**, select `Path` → **Edit...** → **New**.
4. Add your MySQL `bin` folder (typically):
   ```text
   C:\Program Files\MySQL\MySQL Server 8.0\bin
   ```
5. Click **OK** on all dialogs and open a **new** terminal window.

---

# 3. Installing MySQL on macOS

### Option A: Using Homebrew (Recommended)

```bash
brew install mysql
brew services start mysql
```

Secure the root account:

```bash
mysql_secure_installation
```

Install MySQL Workbench (optional GUI):

```bash
brew install --cask mysqlworkbench
```

### Option B: Official DMG Installer

1. Download the macOS DMG from https://dev.mysql.com/downloads/mysql/
2. Run the `.pkg` installer and set your root password during setup.
3. Download **MySQL Workbench** from https://dev.mysql.com/downloads/workbench/

---

# 4. Installing MySQL on Linux (Ubuntu / Debian)

```bash
sudo apt update
sudo apt install mysql-server
sudo systemctl start mysql
sudo systemctl enable mysql
```

Run the security script to set a root password and remove insecure defaults:

```bash
sudo mysql_secure_installation
```

Check that the service is running:

```bash
sudo systemctl status mysql
```

---

# 5. Verify Your Installation

Open a terminal (PowerShell, Command Prompt, or bash) and run:

```bash
mysql --version
```

Example output:

```text
mysql  Ver 8.0.xx for Win64 on x86_64 (MySQL Community Server - GPL)
```

Connect to the MySQL server as `root`:

```bash
mysql -u root -p
```

Enter the root password you set during installation. When connected, your prompt changes to:

```text
mysql>
```

Try these quick test commands:

```sql
SELECT VERSION();
SHOW DATABASES;
EXIT;
```

---

# 6. Connecting with MySQL Workbench

1. Open **MySQL Workbench**.
2. Click the **Local instance MySQL80** card (or click **`+`** next to *MySQL Connections*).
3. Connection settings:
   - **Hostname:** `127.0.0.1`
   - **Port:** `3306`
   - **Username:** `root`
4. Click **Test Connection**, enter your password, and click **OK**.
5. Open the connection to reach the SQL query editor.
6. Run a query by pressing **`Ctrl + Enter`** (current statement) or **`Ctrl + Shift + Enter`** (entire script).

---

# 7. Common Installation Issues & Fixes

| Issue | Likely Cause | Fix |
|---|---|---|
| `'mysql' is not recognized...` | `bin` folder not in `PATH` | Add `C:\Program Files\MySQL\MySQL Server 8.0\bin` to `PATH` and restart your terminal. |
| `Access denied for user 'root'@'localhost'` | Wrong password entered | Re-check password (note: typing password in CLI hides characters). Reset via MySQL Configurator if forgotten. |
| `Can't connect to MySQL server on '127.0.0.1' (10061)` | MySQL service is stopped | Windows: open `services.msc` → start `MySQL80`. Linux: `sudo systemctl start mysql`. macOS: `brew services start mysql`. |
| Port `3306` already in use | Another MySQL/MariaDB instance running | Stop the conflicting service or configure port `3307` during setup. |
| `Error Code: 1175` (Safe Update Mode) | `UPDATE` or `DELETE` without key column in `WHERE` | Always filter with a `PRIMARY KEY` in `WHERE`, or toggle *Safe Updates* in Workbench preferences. |

---

# 8. Quick CLI Cheat Sheet

| Command | Description |
|---|---|
| `mysql -u root -p` | Log in to MySQL server as `root` |
| `SHOW DATABASES;` | List all databases |
| `CREATE DATABASE my_db;` | Create a new database |
| `USE my_db;` | Switch to a database |
| `SHOW TABLES;` | List tables in the current database |
| `DESCRIBE table_name;` | Show columns and data types of a table |
| `EXIT;` or `QUIT;` | Close the MySQL CLI session |

---

# 9. Next Step

Now that MySQL is installed and working, read [SQL_BEGINNER_MANUAL.md](./SQL_BEGINNER_MANUAL.md) to learn SQL basics, data types, constraints, and core commands.

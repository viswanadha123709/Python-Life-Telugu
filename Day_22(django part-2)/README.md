# Django Basic Calculator (Using Django Template Language)

## About This Project

This mini project is part of **Day 22 (Django Part-2)** and demonstrates how to build a **Basic Calculator** using Python, Django, HTML, CSS, and the **Django Template Language (DTL)** — with **no JavaScript**.

It is designed for beginners to understand how:
- A Django template renders dynamic data from a view.
- An HTML form sends data to the backend using `POST`.
- Django protects forms using `{% csrf_token %}`.
- Views validate user input, perform calculations, and send results or errors back to the template.

---

# 1. Features

- Supports four basic operations:
  - Addition (`+`)
  - Subtraction (`−`)
  - Multiplication (`×`)
  - Division (`÷`)
- Works with whole numbers, negative numbers, and decimal numbers.
- Handles division by zero and invalid inputs with clear error messages.
- Keeps the entered numbers visible after submitting the form.
- Highlights the last clicked operator button.
- Includes a **Clear** button using a simple HTML link (`<a href="{% url 'home' %}">`) — **zero JavaScript**.
- Cleans up whole-number results (for example, `10 ÷ 2` displays `5` instead of `5.0`).
- Includes basic automated tests in `calculator/tests.py`.

---

# 2. Project Structure

```text
Day_22(django part-2)/
│
├── README.md
│
└── sample_project/
    │
    ├── manage.py
    │
    ├── myproject/
    │   ├── __init__.py
    │   ├── asgi.py
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    │
    └── calculator/
        ├── migrations/
        │   └── __init__.py
        ├── templates/
        │   └── calculator/
        │       └── calculator.html
        ├── __init__.py
        ├── admin.py
        ├── apps.py
        ├── models.py
        ├── tests.py
        ├── urls.py
        └── views.py
```

---

# 3. How to Run This Project

### Step 1: Move into the project folder

```bash
cd "Day_22(django part-2)/sample_project"
```

### Step 2: Create a Virtual Environment

```bash
python -m venv myenv
```

### Step 3: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\myenv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
myenv\Scripts\activate
```

**Linux / macOS:**

```bash
source myenv/bin/activate
```

### Step 4: Install Django

```bash
pip install django
```

### Step 5: Run the Development Server

```bash
python manage.py runserver
```

> **Note:** This calculator does not use any database models, so you do not need to run migrations for it to work. You may see a default Django message in the terminal about unapplied built-in migrations — that is normal and safe to ignore for this mini project (or you can run `python manage.py migrate` if you want to clear that message).

### Step 6: Open in Browser

Visit:

```text
http://127.0.0.1:8000/
```

---

# 4. Django Template Language (DTL) Concepts Used

This project uses the most important beginner DTL tags and variables inside `calculator/templates/calculator/calculator.html`:

| DTL Syntax | Purpose | Where Used |
|---|---|---|
| `{{ variable }}` | Displays data sent from the view | `{{ num1 }}`, `{{ num2 }}`, `{{ symbol }}`, `{{ result }}`, `{{ error }}` |
| `{% csrf_token %}` | Protects `POST` forms from Cross-Site Request Forgery | Inside `<form method="POST">` |
| `{% url 'home' %}` | Generates the URL from its route name instead of hardcoding | Form `action` and **Clear** link `href` |
| `{% for ... in ... %}` | Loops over the list of operations from `views.py` | Renders the `+`, `−`, `×`, `÷` buttons |
| `{% if ... %} / {% elif ... %} / {% else %}` | Shows content conditionally | Displays error message, result box, or hint box |

### Why `{% elif result is not None %}`?

If a user calculates `7 − 7`, the answer is `0`.

- In Django templates, `{% if result %}` treats `0` as `False`, so the result box would stay hidden!
- Using `{% elif result is not None %}` makes sure `0` is still displayed properly.

### Why No JavaScript?

Each operator button is a standard HTML submit button:

```html
<button type="submit" name="operation" value="{{ value }}">
    {{ label }}
</button>
```

When you click `+`, `−`, `×`, or `÷`, the browser automatically sends `num1`, `num2`, and `operation` to Django via HTTP `POST`. The Python view computes the answer and renders the template again.

And the **Clear** button is simply:

```html
<a href="{% url 'home' %}" class="btn-clear">Clear</a>
```

Clicking it sends a fresh `GET` request to the home page, resetting all inputs and output.

---

# 5. Request-Response Workflow

```text
        User / Browser
              |
              | 1. Enter num1, num2 & click (+, −, ×, ÷)
              |    HTTP POST Request
              v
      myproject/urls.py
              |
              | include('calculator.urls')
              v
     calculator/urls.py
              |
              | path('', views.home, name='home')
              v
     calculator/views.py
              |
              | 2. Validate numbers & calculate result
              | 3. Build context dictionary
              v
  calculator/templates/calculator/calculator.html
              |
              | 4. DTL fills in {{ num1 }}, {{ result }}, {% if %}...
              v
        User / Browser
              (Displays updated HTML page with result or error)
```

---

# 6. Key Files Explained

### `myproject/settings.py`
Registers the `calculator` app inside `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    ...
    'calculator',
]
```

And keeps `'APP_DIRS': True` in `TEMPLATES` so Django automatically finds `calculator/templates/calculator/calculator.html`.

### `myproject/urls.py`
Connects the root URL (`''`) to `calculator.urls` using `include()`.

### `calculator/urls.py`
Maps `''` to `views.home` with `name='home'`.

### `calculator/views.py`
- Defines the `OPERATIONS` list for the template loop.
- On `GET`: renders the empty calculator form.
- On `POST`: reads `num1`, `num2`, and `operation`, checks for invalid numbers and division by zero, performs the calculation, formats whole numbers cleanly (e.g., `10.0` -> `10`), and passes everything in `context` to the template.

### `calculator/templates/calculator/calculator.html`
Pure HTML + embedded CSS + Django Template Language (no external libraries, no JavaScript).

---

# 7. Running Tests

Run the included unit tests from inside `sample_project/`:

```bash
python manage.py test
```

The tests check:
- Initial page load (`GET`)
- Addition, subtraction (including a `0` result), multiplication, and division
- Division by zero error handling
- Invalid number input and invalid operation handling
- Confirmation that no `<script>` tag is rendered

---

# 8. Learning Outcome

After completing this mini project, you will understand how to:
- Create and connect a Django app with `include()` and app-level `urls.py`.
- Store and load HTML templates inside an app's `templates/` folder.
- Pass Python data from `views.py` to HTML using a `context` dictionary.
- Handle `GET` and `POST` requests in Django views.
- Use `{% csrf_token %}`, `{% url %}`, `{% for %}`, `{% if %}`, and `{{ variable }}` in Django Template Language.
- Build a working interactive web app using only Python, Django, HTML, and CSS — without JavaScript.

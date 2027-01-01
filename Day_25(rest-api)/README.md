# REST API Beginner Manual

## About This Guide

This guide is part of **Day 25 (REST API)** and explains **REST APIs** from scratch in a simple, beginner-friendly way.

If you have already learned Python, Django ([Day 21](../Day_21(django%20part-1)) & [Day 22](../Day_22(django%20part-2)/README.md)), and MySQL ([Day 23](../Day_23(my_sql_part-1)/README.md) & [Day 24](../Day_24(my_sql_part-2)/README.md)), REST APIs are the bridge that connects your **backend & database** to **websites, mobile apps, and other services**.

---

# 1. What is an API?

**API** stands for **Application Programming Interface**.

In simple words, an API is a **messenger** that allows two different software applications to talk to each other using a clear set of rules.

### The Restaurant Analogy

Imagine you are sitting in a restaurant:

| Real World | Software World |
|---|---|
| **You (Customer)** | **Client** (browser, mobile app, Postman, Python script) |
| **Waiter** | **API** (takes your request to the kitchen and brings back the food) |
| **Kitchen** | **Server** (processes the request using business logic) |
| **Pantry / Fridge** | **Database** (stores the data, e.g., MySQL) |
| **Menu** | **API Documentation** (lists what you can order/request) |

```text
+------------------+       1. Request        +---------------+       2. Query        +--------------+
|                  | ----------------------> |               | --------------------> |              |
|      Client      |                         |  Server / API |                       |   Database   |
| (Web / Mobile /  | <---------------------- |   (Django)    | <-------------------- |   (MySQL)    |
|  Python Script)  |       4. Response       |               |       3. Data         |              |
+------------------+        (JSON)           +---------------+                       +--------------+
```

You never walk into the kitchen yourself to cook — you simply ask the waiter (API), and the waiter brings back the result.

---

# 2. What is a REST API?

**REST** stands for **REpresentational State Transfer**.

A **REST API** (also called a **RESTful API**) is a web API that follows a simple, standard set of rules using **HTTP** (the same protocol your web browser uses to load websites).

Instead of sending back full HTML pages (with colors, buttons, and layouts), a REST API usually sends back raw structured data — almost always in **JSON** format — so *any* client (web app, Android app, iOS app, or Python script) can use it.

### The 6 Core Principles of REST

| Principle | Simple Explanation |
|---|---|
| **1. Client-Server** | The client (UI) and server (data/logic) are separate. You can redesign the mobile app without rewriting the backend. |
| **2. Stateless** | The server does **not** remember previous requests. Every request must include all the information needed (such as an auth token). |
| **3. Uniform Interface** | APIs use consistent, predictable URLs (nouns like `/students`) and standard HTTP methods (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`). |
| **4. Cacheable** | Responses should clearly say whether clients can temporarily save (cache) them to make things faster. |
| **5. Layered System** | A client does not need to know if it talks directly to the final server or through layers like load balancers, caches, or security gateways. |
| **6. Code on Demand (Optional)** | Servers *can* optionally send executable code (like JavaScript) to the client, though most REST APIs just send data. |

---

# 3. Anatomy of an HTTP Request & Response

Every conversation with a REST API has two parts: a **Request** (client → server) and a **Response** (server → client).

## 3.1 Breaking Down a Request URL

```text
https://api.example.com/api/v1/students/42?course=python&sort=marks
\___/   \_____________/\______/\_______/\/ \______________________/
  |            |          |        |     |            |
Protocol     Domain    Base Path Resource ID     Query Parameters
```

| Part | Meaning |
|---|---|
| **Protocol** | `http` or `https` (always prefer `https` in real apps because it is encrypted). |
| **Domain** | Address of the server hosting the API (`api.example.com`). |
| **Base Path / Version** | Often includes API versioning such as `/api/v1`. |
| **Resource (Endpoint)** | The data collection you are working with (`students`). |
| **Path Parameter** | Identifies one specific item (`42` → student with ID 42). |
| **Query Parameters** | Optional filters/options after `?`, separated by `&` (`course=python&sort=marks`). |

## 3.2 Parts of an HTTP Request

```http
POST /api/v1/students HTTP/1.1
Host: api.example.com
Content-Type: application/json
Authorization: Bearer your_token_here

{
  "name": "Aarav",
  "course": "Python",
  "marks": 92
}
```

| Part | Purpose |
|---|---|
| **Method** | Action to perform (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`). |
| **Endpoint / URL** | Where to send the request. |
| **Headers** | Extra metadata (e.g., `Content-Type`, `Authorization`). |
| **Body** | Data sent to the server (used in `POST`, `PUT`, `PATCH`; normally empty in `GET`/`DELETE`). |

## 3.3 Parts of an HTTP Response

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": 43,
  "name": "Aarav",
  "course": "Python",
  "marks": 92
}
```

| Part | Purpose |
|---|---|
| **Status Code** | 3-digit number telling you what happened (`201 Created`, `404 Not Found`, etc.). |
| **Headers** | Metadata about the response (e.g., data format is JSON). |
| **Body** | The returned data (or an error message if something went wrong). |

---

# 4. HTTP Methods & CRUD Operations

REST APIs map the 4 database **CRUD** operations (**C**reate, **R**ead, **U**pdate, **D**elete) directly to HTTP methods:

| HTTP Method | CRUD Operation | Meaning | Request Body? | Safe? | Idempotent? | Example |
|---|---|---|---|---|---|---|
| **`GET`** | **Read** | Fetch data (do not change anything) | No | Yes | Yes | `GET /students` or `GET /students/42` |
| **`POST`** | **Create** | Add a new item | Yes | No | No | `POST /students` |
| **`PUT`** | **Update (Replace)** | Replace the **entire** item | Yes | No | Yes | `PUT /students/42` |
| **`PATCH`** | **Update (Partial)** | Update **only specific fields** | Yes | No | Usually | `PATCH /students/42` |
| **`DELETE`** | **Delete** | Remove an item | Usually No | No | Yes | `DELETE /students/42` |

> **Beginner Terms Explained:**
> - **Safe** means calling it does **not** modify data on the server (`GET` only reads).
> - **Idempotent** means sending the exact same request **multiple times** leaves the server in the **same state** as sending it once (e.g., deleting student `42` twice still results in student `42` being gone; running `POST /students` twice creates *two* students).

### `PUT` vs `PATCH` Example

Suppose student `42` currently is:

```json
{
  "id": 42,
  "name": "Priya",
  "course": "Python",
  "marks": 85
}
```

- **`PATCH /students/42`** — Send **only** the field you want to change:
  ```json
  { "marks": 95 }
  ```
- **`PUT /students/42`** — Send the **complete** updated object:
  ```json
  {
    "name": "Priya",
    "course": "Python",
    "marks": 95
  }
  ```

---

# 5. HTTP Status Codes Cheatsheet

Every response includes a **3-digit status code**. The first digit tells you the category:

| Range | Category | Quick Meaning |
|---|---|---|
| **`1xx`** | Informational | Request received, still processing. |
| **`2xx`** | Success | Everything worked! |
| **`3xx`** | Redirection | Go to a different URL. |
| **`4xx`** | Client Error | Something was wrong with **your request**. |
| **`5xx`** | Server Error | Something broke on **the server**. |

### Most Common Status Codes You Will Meet

| Code | Name | When It Happens |
|---|---|---|
| **`200`** | OK | Standard success (e.g., `GET`, `PUT`, `PATCH` succeeded). |
| **`201`** | Created | A new resource was created (usually after `POST`). |
| **`204`** | No Content | Succeeded, with no response body (common after `DELETE`). |
| **`301` / `302`** | Redirect | Resource moved permanently (`301`) or temporarily (`302`). |
| **`400`** | Bad Request | Invalid JSON, missing required field, or bad input. |
| **`401`** | Unauthorized | Not logged in / missing or invalid auth token. |
| **`403`** | Forbidden | Logged in, **but** you don't have permission for this action. |
| **`404`** | Not Found | URL or item ID does not exist. |
| **`405`** | Method Not Allowed | Wrong HTTP method (e.g., sending `DELETE` to a read-only URL). |
| **`409`** | Conflict | Conflict with existing data (e.g., duplicate email address). |
| **`422`** | Unprocessable Entity | Valid JSON syntax, but validation failed (e.g., negative age). |
| **`429`** | Too Many Requests | You hit the API rate limit — slow down! |
| **`500`** | Internal Server Error | Unexpected bug/crash in the backend code. |
| **`502`** | Bad Gateway | Server/proxy got an invalid response from an upstream service. |
| **`503`** | Service Unavailable | Server is temporarily down or overloaded. |

> **Easy way to remember `401` vs `403`:**
> - `401`: *"Who are you?"* (Please authenticate / log in.)
> - `403`: *"I know who you are, but you are not allowed here."* (Permission denied.)

---

# 6. JSON — The Language of REST APIs

**JSON** stands for **JavaScript Object Notation**. Even though the name mentions JavaScript, JSON is used across **every** language (Python, Java, C#, Go, etc.) because it is lightweight and easy for both humans and machines to read.

### JSON Example

```json
{
  "id": 101,
  "name": "Kiran",
  "is_active": true,
  "marks": 88.5,
  "nickname": null,
  "skills": ["Python", "Django", "SQL"],
  "address": {
    "city": "Hyderabad",
    "country": "India"
  }
}
```

### JSON Syntax Rules

1. Data is in **`"key": value`** pairs.
2. **Keys and strings** must always use **double quotes** `"..."` (never single quotes `'...'`).
3. No **trailing commas** after the last item in an object or list.
4. No **comments** allowed in standard JSON.

### JSON vs Python Data Types

| JSON | Python Equivalent | Example |
|---|---|---|
| Object `{}` | `dict` | `{"name": "Kiran"}` |
| Array `[]` | `list` | `["Python", "SQL"]` |
| String `"..."` | `str` | `"Hyderabad"` |
| Number | `int` or `float` | `101`, `88.5` |
| Boolean | `bool` | `true`/`false` ↔ `True`/`False` |
| `null` | `None` | `null` ↔ `None` |

---

# 7. REST API URL Design Best Practices

Good URLs are simple, clean, and easy to guess without constantly reading docs.

| Practice | Bad Example | Good Example |
|---|---|---|
| Use **nouns**, not verbs | `/getAllStudents`, `/deleteStudent/42` | `GET /students`, `DELETE /students/42` |
| Use **plural** resource names | `/student/42` | `/students/42` |
| Use **lowercase** and **hyphens** | `/StudentDetails/42` | `/student-details/42` |
| Show **parent-child** relationships | `/getCoursesForStudent42` | `/students/42/courses` |
| Use **query params** for filtering/sorting | `/students/python/top` | `/students?course=python&sort=marks` |
| Add **pagination** for large lists | Returning 1,000,000 rows | `/students?page=2&limit=20` |
| **Version** your API | `/students` (breaks old apps on change) | `/api/v1/students` |

---

# 8. Authentication & Security Basics

Because REST APIs are **stateless**, protected endpoints need proof of who is making the request on **every call**.

| Method | How It Works | Common Use |
|---|---|---|
| **API Key** | A secret key sent in a header (e.g., `X-API-Key: abc123`) or query param. | Weather, maps, and third-party public APIs. |
| **Bearer Token / JWT** | After login, server returns a token. Client sends `Authorization: Bearer <token>`. | Web apps, mobile apps, microservices. |
| **Basic Auth** | Sends Base64-encoded `username:password` in the `Authorization` header. | Simple internal tools (only over HTTPS). |
| **OAuth 2.0** | Lets a user grant limited access without sharing their password. | "Sign in with Google / GitHub". |

### Basic Security Rules for Beginners

- Always use **`https://`** in production so data and tokens are encrypted in transit.
- **Never commit** API keys, tokens, or passwords to GitHub — store them in **environment variables** (`.env` file added to `.gitignore`).
- Validate **all** input on the server (never trust data just because it came from your own frontend).
- Return clear, safe error messages (do not leak database passwords or full stack traces to users).

---

# 9. Testing REST APIs (Hands-On Tools)

You do not need to build a frontend just to test a REST API. You can try these tools using the free practice API: `https://jsonplaceholder.typicode.com`.

### Popular Testing Tools

| Tool | Best For |
|---|---|
| **Web Browser** | Quick checks of simple `GET` URLs. |
| **Postman / Insomnia** | Visual app for testing all methods, headers, JSON bodies, and saved collections. |
| **Thunder Client (VS Code)** | Lightweight Postman-like extension right inside VS Code. |
| **`curl`** | Fast testing straight from your terminal. |

### Quick `curl` Examples

> Note: On **Windows PowerShell**, use `curl.exe` instead of `curl` (PowerShell aliases `curl` to `Invoke-WebRequest`).

**1. `GET` — Read all posts (or one post)**
```bash
curl.exe https://jsonplaceholder.typicode.com/posts/1
```

**2. `POST` — Create a new post**
```bash
curl.exe -X POST https://jsonplaceholder.typicode.com/posts ^
  -H "Content-Type: application/json" ^
  -d "{\"title\":\"Hello REST\",\"body\":\"My first API call\",\"userId\":1}"
```

**3. `PUT` — Replace a post**
```bash
curl.exe -X PUT https://jsonplaceholder.typicode.com/posts/1 ^
  -H "Content-Type: application/json" ^
  -d "{\"id\":1,\"title\":\"Updated Title\",\"body\":\"Replaced content\",\"userId\":1}"
```

**4. `PATCH` — Partially update a post**
```bash
curl.exe -X PATCH https://jsonplaceholder.typicode.com/posts/1 ^
  -H "Content-Type: application/json" ^
  -d "{\"title\":\"Only Title Updated\"}"
```

**5. `DELETE` — Delete a post**
```bash
curl.exe -X DELETE https://jsonplaceholder.typicode.com/posts/1
```

*(JSONPlaceholder is a fake practice API: it simulates success responses without permanently saving changes.)*

---

# 10. Consuming a REST API in Python (`requests`)

The most popular library for calling REST APIs from Python is **`requests`**.

### Step 1: Install `requests`

```bash
pip install requests
```

### Step 2: `GET` Request (Read Data)

```python
import requests

url = "https://jsonplaceholder.typicode.com/users/1"
response = requests.get(url, timeout=10)

if response.status_code == 200:
    user = response.json()  # Converts JSON response into a Python dict
    print("Name:", user["name"])
    print("Email:", user["email"])
else:
    print("Request failed with status:", response.status_code)
```

### Step 3: `POST` Request (Send Data)

```python
import requests

url = "https://jsonplaceholder.typicode.com/posts"
payload = {
    "title": "Learning REST APIs",
    "body": "REST APIs are simple and powerful!",
    "userId": 1,
}

response = requests.post(url, json=payload, timeout=10)

print("Status Code:", response.status_code)  # 201 Created
print("Response JSON:", response.json())
```

### Step 4: Proper Error Handling

```python
import requests

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=10,
    )
    response.raise_for_status()  # Raises an error for 4xx / 5xx status codes
    data = response.json()
    print(data["title"])
except requests.exceptions.Timeout:
    print("The request timed out.")
except requests.exceptions.HTTPError as err:
    print("HTTP error occurred:", err)
except requests.exceptions.RequestException as err:
    print("Network error:", err)
```

> **Tip:** Passing `json=payload` automatically converts your Python dictionary to JSON **and** sets the `Content-Type: application/json` header for you.

---

# 11. Preview: Building a REST API in Django

Since you already explored Django, here is the simplest possible API endpoint using Django's built-in `JsonResponse`:

```python
# myapp/views.py
from django.http import JsonResponse

def student_info(request):
    data = {
        "id": 1,
        "name": "Aarav",
        "course": "Python",
        "marks": 92,
    }
    return JsonResponse(data)
```

```python
# myapp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("api/student/", views.student_info, name="student_info"),
]
```

Visiting `http://127.0.0.1:8000/api/student/` returns JSON instead of HTML!

For real-world Django APIs, developers use **Django REST Framework (DRF)** (`pip install djangorestframework`), which adds serializers, validation, authentication, permissions, pagination, and a built-in browsable API automatically.

---

# 12. Common Beginner Mistakes & Fixes

| Mistake | Why It Happens / How to Fix |
|---|---|
| **Confusing `401` and `403`** | `401` = not authenticated (log in / check token). `403` = authenticated, but no permission. |
| **Sending invalid JSON** | Check for single quotes `'key'`, trailing commas, or missing braces `{}`. |
| **Forgetting `Content-Type: application/json`** | The server may not parse your request body. Set the header (or use `json=...` in Python `requests`). |
| **Wrong HTTP method (`405`)** | Make sure you are not sending `GET` when the endpoint expects `POST`, or vice versa. |
| **Wrong URL or missing trailing slash (`404`)** | Double-check typos, IDs, and frameworks like Django that expect `/api/students/` with a trailing slash. |
| **CORS error in browser** | Browsers block frontend requests to a different domain/port unless the backend explicitly allows it (e.g., `django-cors-headers`). |
| **Hardcoding API keys in code** | Anyone who sees your GitHub repo can steal your key. Use `.env` / environment variables instead. |
| **Forgetting `timeout` in `requests`** | Without `timeout=10`, your Python script can hang forever if the server stops responding. |

---

# 13. Quick Reference Summary

| Question | Short Answer |
|---|---|
| **What is an API?** | A messenger that lets two software programs communicate. |
| **What is REST?** | A standard architectural style for building web APIs over HTTP. |
| **Most common data format?** | **JSON** (`"key": value`). |
| **Read data?** | **`GET`** (`200 OK`) |
| **Create data?** | **`POST`** (`201 Created`) |
| **Replace full item?** | **`PUT`** (`200 OK`) |
| **Update part of an item?** | **`PATCH`** (`200 OK`) |
| **Delete data?** | **`DELETE`** (`204 No Content` or `200 OK`) |
| **Client mistake codes?** | **`4xx`** (`400`, `401`, `403`, `404`, `422`, `429`) |
| **Server mistake codes?** | **`5xx`** (`500`, `502`, `503`) |
| **Best tool to practice?** | Postman / Thunder Client / `curl` / Python `requests` |
| **Next step with Django?** | Learn **Django REST Framework (DRF)** |

---

Happy Learning! Once you are comfortable with these basics, try calling 2–3 endpoints on [JSONPlaceholder](https://jsonplaceholder.typicode.com) using Postman or Python `requests`, and then build your first CRUD API with **Django REST Framework**.

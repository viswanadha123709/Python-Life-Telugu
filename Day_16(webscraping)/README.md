# Web Scraping Basics with Python

## About This Project

This project covers the basics of **Web Scraping using Python**.

Web scraping is the process of collecting data from websites automatically instead of manually copying information.

In this project, we use Python libraries to:
- Send HTTP requests to websites.
- Extract HTML content.
- Parse HTML using BeautifulSoup.
- Extract useful information using Regular Expressions.
- Store extracted data using Pandas.
- Filter and display the collected data.
- Export data into a CSV file.

## Libraries Used

| Library | Purpose |
|---|---|
| Requests | To send HTTP requests and retrieve webpage content |
| BeautifulSoup | To parse HTML and extract information |
| Regular Expressions (re) | To extract specific patterns from text |
| Pandas | To store, organize, filter, and analyze data |

## Concepts Covered

### 1. Sending HTTP Requests

Using the Requests library to access a website and retrieve its HTML content.

### 2. Parsing HTML

Using BeautifulSoup to understand the HTML structure of a webpage.

### 3. Finding HTML Elements

Extracting specific elements using:
- `find()`
- `find_all()`
- `select()`

### 4. Extracting Data

Collecting useful information such as:
- Product names
- Product prices
- Product ratings
- Other available details

### 5. Regular Expressions

Using the `re` module to identify and extract specific patterns from text.

### 6. Data Handling with Pandas

Storing the extracted information in a Pandas DataFrame.

### 7. Filtering Data

Filtering the collected data based on conditions such as:
- Price range
- Product name
- Other product attributes

### 8. Exporting Data

Saving the collected information into a CSV file using Pandas.

## Project Structure

```text
webscraping-basics/
│
├── webscraping.py
├── README.md
└── requirements.txt
```

## Practical Reference Project

For a real-world implementation of web scraping, refer to my existing project:

### [Realme Mobile Scraper](https://github.com/viswanadha123709/realme-mobile-scraper)

This project demonstrates scraping Realme 5G mobile phone details from Flipkart.

It includes:
- Extracting mobile names and prices.
- Extracting RAM and ROM details.
- Organizing scraped data using Pandas.
- Filtering mobiles based on price, RAM, ROM, and name.
- Displaying filtered results.

The Realme Mobile Scraper is the practical reference for the concepts covered in this repository.

## Learning Outcome

After completing this project, I understood how to:
- Retrieve webpage content using HTTP requests.
- Understand and parse HTML structures.
- Extract information from websites.
- Use Regular Expressions for pattern matching.
- Store and manipulate scraped data using Pandas.
- Filter and export collected data.

---

**Note:** Web scraping should always respect a website's terms of service, robots.txt rules, and applicable policies. Avoid excessive requests and do not collect private or restricted information.

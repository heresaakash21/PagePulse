# 🚀 PagePulse

PagePulse is a Flask-based web application that analyzes a website's SEO and basic performance metrics.

## Features

- HTTP Status Code
- Response Time
- Page Title
- Meta Description
- H1 Count
- H1 Headings
- Missing Image Alt Text
- Word Count
- SEO Score
- JSON API Endpoint

## Tech Stack

- Python
- Flask
- Requests
- BeautifulSoup
- HTML
- CSS

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/heresaakash21/PagePulse.git
cd PagePulse
```

### 2. Create and activate a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open in your browser

```
http://127.0.0.1:5000
```
```

## API

### POST /api/analyze

Request

```json
{
    "url":"https://www.python.org"
}
```

Response

```json
{
    "title":"...",
    "description":"...",
    "status":200,
    "response_time":0.12,
    "word_count":1234,
    "h1_count":5,
    "missing_alt":0,
    "h1_list":[...],
    "seo_score":100
}
```
## Running Tests

Run the unit tests using:

```bash
python -m pytest
```

The project includes tests for:

- Successful website analysis
- Network/request failure
- Missing SEO elements and SEO score calculation

## Design Decisions

### 1. Using BeautifulSoup for HTML Parsing

I chose BeautifulSoup because it provides a simple and reliable way to parse HTML pages and extract SEO-related elements such as the page title, meta description, headings, and image alt attributes. It keeps the implementation clean, lightweight, and easy to maintain.

### 2. Mocking HTTP Requests in Unit Tests

The unit tests use `unittest.mock` to mock `requests.get()` instead of making real HTTP requests. This makes the tests faster, reliable, and independent of internet connectivity or changes to external websites.

### 3. Rule-Based SEO Scoring

I implemented a rule-based SEO scoring system instead of using a complex SEO analysis library. The score is calculated by checking key SEO factors such as meta descriptions, H1 headings, image alt text, and page content length. This approach makes the scoring logic transparent, easy to understand, and simple to extend with additional SEO checks in the future.

## Author

Yericharla Aakash
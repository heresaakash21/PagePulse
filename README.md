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

## Installation

```bash
pip install -r requirements.txt
python app.py
```

Open:

```
http://127.0.0.1:5000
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

## Author

Yericharla Aakash
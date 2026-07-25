import pytest
from unittest.mock import patch, Mock
import requests
from app import analyze_website

def test_analyze_website_success():
    html = """
    <html>
    <head>
        <title>Test Website</title>
        <meta name="description" content="This is a test website">
    </head>
    <body>
        <h1>Welcome</h1>
        <img src="image.jpg" alt="Sample Image">
    </body>
    </html>
    """

    mock_response = Mock()
    mock_response.text = html
    mock_response.status_code = 200

    mock_elapsed = Mock()
    mock_elapsed.total_seconds.return_value = 0.25
    mock_response.elapsed = mock_elapsed
    with patch("app.requests.get", return_value=mock_response):
        result = analyze_website("https://example.com")

    print(result["word_count"])

    assert result["title"] == "Test Website"
    assert result["description"] == "This is a test website"
    assert result["h1_count"] == 1
    assert result["status"] == 200
    assert result["missing_alt"] == 0
    assert result["seo_score"] == 80
    assert result["word_count"] == 3

@patch("app.requests.get")
def test_analyze_website_request_failure(mock_get):

    mock_get.side_effect = requests.exceptions.RequestException

    with pytest.raises(requests.exceptions.RequestException):
        analyze_website("https://example.com")

def test_analyze_website_missing_seo_elements():

    html = """
    <html>
    <head>
        <title>SEO Test</title>
    </head>
    <body>
        <img src="image.jpg">
    </body>
    </html>
    """

    mock_response = Mock()
    mock_response.text = html
    mock_response.status_code = 200

    mock_elapsed = Mock()
    mock_elapsed.total_seconds.return_value = 0.15
    mock_response.elapsed = mock_elapsed

    with patch("app.requests.get", return_value=mock_response):
        result = analyze_website("https://example.com")

    assert result["title"] == "SEO Test"
    assert result["description"] == "No meta description found"
    assert result["status"] == 200
    assert result["h1_count"] == 0
    assert result["missing_alt"] == 1
    assert result["word_count"] == 2
    assert result["h1_list"] == []
    assert result["seo_score"] == 35
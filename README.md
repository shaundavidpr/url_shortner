# URL Shortener

A simple URL Shortener web application built using FastAPI and Python.

## Features

* Shorten long URLs into unique short links
* Redirect short links to the original URL
* URL validation
* Click count tracking
* History of all shortened URLs
* Simple HTML interface

## Technologies Used

* Python
* FastAPI
* Jinja2
* Uvicorn
* JSON (for data storage)

## Project Structure

```text
url-shortener/
│
├── app.py
├── urls.json
├── README.md
│
└── templates/
    └── index.html
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/url-shortener.git
cd url-shortener
```

Install the required packages:

```bash
pip install fastapi uvicorn jinja2 python-multipart
```

## Running the Application

Start the server:

```bash
uvicorn app:app --reload
```

Open your browser and visit:

```text
http://127.0.0.1:8000
```

## How It Works

1. Enter a long URL in the input field.
2. Click the "Shorten" button.
3. A unique short code is generated and stored.
4. The shortened URL appears in the history table.
5. Clicking the shortened URL redirects to the original website.
6. Every visit increases the click count.

## Example

Original URL:

```text
https://www.google.com
```

Generated Short URL:

```text
http://127.0.0.1:8000/aB12Cd
```

## Future Improvements

* Database integration (MySQL/PostgreSQL)
* User authentication
* Custom short URLs
* URL expiration dates
* Analytics dashboard

## Author

Shaun David Prince

## License

This project is created for learning and internship assessment purposes.

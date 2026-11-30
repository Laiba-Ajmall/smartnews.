# Smart News

A Django web application that fetches live news from The Guardian Open Platform, stores every article in a local database so it keeps working offline, analyzes sentiment locally, generates article summaries, and shows an analytics dashboard.

Built for CS371 (UW/CS/FA26/CS371/MLS).

## Features

- **News listing**: latest articles with image, source, short description, and pagination
- **Section filters**: World, Technology, Business, Sport, Science, Environment
- **Article detail page**: full content, image, source, publication date
- **Local sentiment analysis**: classifies an article as Positive, Negative, or Neutral using my own word-list logic in Python (no external API)
- **Summarization**: generates a short summary of the article and shows it on the detail page
- **Offline mode**: if the internet or API is down, cached articles from the local database are shown with a clear message, and the app never crashes
- **Network handling**: online/offline status in the header, and automatic refresh when the connection comes back
- **Analytics dashboard**: total and processed articles, positive/negative/neutral counts, and Chart.js charts (doughnut, bar, stacked share bar) with a sentiment index
- **Newspaper-style UI**: serif masthead, scrolling headline ticker, lead story, story grid, and a restyled Django admin
- **Works fully offline**: no CDN is used, and Chart.js is stored locally

## Tech Stack

- Python 3
- Django 5.2
- SQLite
- Chart.js (stored locally)
- HTML and CSS (no Bootstrap)
- The Guardian Open Platform API

## Project Structure

```
smartnews/
├── config/              # Django project settings and main urls
├── news/                # Fetching, storing and showing articles
│   ├── static/news/     # chart.umd.min.js (local copy)
│   └── templates/news/  # article_list.html, article_detail.html
├── insights/            # Sentiment analysis, summary, dashboard
│   ├── sentiment.py     # Local sentiment logic
│   ├── summarizer.py    # Summary generation
│   └── templates/insights/dashboard.html
├── templates/
│   ├── base.html        # Shared layout, ticker, status bar
│   └── admin/base_site.html
└── manage.py
```

## How to Run

1. Clone the repository

```bash
git clone https://github.com/Laiba-Ajmall/smartnews.git
cd smartnews
```

2. Create and activate a virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install the requirements

```bash
pip install -r requirements.txt
```

4. Add your Guardian API key

Get a free key from https://open-platform.theguardian.com/ and put it where the project reads it (see `config/settings.py`). Do not upload your real key to GitHub.

5. Set up the database

```bash
python manage.py migrate
python manage.py createsuperuser
```

6. Start the server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

- News: http://127.0.0.1:8000/
- Dashboard: http://127.0.0.1:8000/dashboard/
- Admin: http://127.0.0.1:8000/admin/

## How Offline Mode Works

1. Every article fetched from the API is saved in the database.
2. If the API cannot be reached, the app loads articles from the database and shows a "cached news" message.
3. The browser checks the connection status every 15 seconds. When it comes back online, the app refreshes the news automatically.

## How Sentiment Analysis Works

When you click **Analyze Article**, the article text is compared against lists of positive and negative words. The balance between them gives a score, and the article is labeled Positive, Negative, or Neutral. Everything runs locally in Python.

## Screenshots

### Home page
![Home](screenshots/home.png)

### Offline mode (cached news)
![Offline mode](screenshots/offline.png)

### Analytics dashboard
![Dashboard](screenshots/dashboard.png)
![Charts](screenshots/charts.png)

### Admin panel
![Admin](screenshots/admin.png)

## Author

Laiba Ajmal
# Django Web Scraping App

This Django application includes a web scraper that collects data from Hacker news websites and stores it in the database for display or processing.

## 📌 Features
- Scrapes data from a specified website
- Saves results to the database
- Accessible via Django views & templates
- Easy to run via management commands or on server start

---

## 🚀 Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/yourproject.git
cd news_scraper

python -m venv venv (recommended)
# Activate venv

venv\Scripts\activate (Windows)

source venv/bin/activate (Linux/Mac)

pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate

python manage.py createsuperuser (to access the admin panel)

python manage.py scrape_news (to perform scraping)

python manage.py runserver

```
## Note

- If you want to use Postgres db complete the setup in settings/base.py db section by uncommenting the setup and replacing the place holders with real values.

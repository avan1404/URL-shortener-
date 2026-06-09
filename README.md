# URL Shortener
A simple web app that converts long URLs into short, shareable links.
Built with Python, Flask, and SQLite.Applying OOP concepts for clean, modular code.

## Features
- Paste any long URL and get a short link instantly
- Short codes are randomly generated (e.g. `localhost:5000/aB3xYz`)
- URLs are stored persistently in a local SQLite database
- Visiting a short link redirects you to the original URL

## Tech Stack
- **Python** — core logic and OOP class structure
- **Flask** — lightweight web framework for routing
- **SQLite** — local database to store URL mappings

## Project Structure
app.py — Flask routes, URLShortener class, and database setup
urls.db — Auto-created SQLite database (generated on first run)

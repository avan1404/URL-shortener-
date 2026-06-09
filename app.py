from flask import Flask, request, redirect
import sqlite3
import random
import string

app = Flask(__name__)


def init_db():
    conn = sqlite3.connect("urls.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS urls (
            short_code TEXT PRIMARY KEY,
            long_url TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


class URLShortener:

    def generate_code(self):
        return "".join(
            random.choices(
                string.ascii_letters + string.digits,
                k=6
            )
        )

    def save_url(self, short_code, long_url):

        conn = sqlite3.connect("urls.db")

        conn.execute(
            "INSERT INTO urls VALUES (?, ?)",
            (short_code, long_url)
        )

        conn.commit()
        conn.close()

    def get_long_url(self, short_code):

        conn = sqlite3.connect("urls.db")

        result = conn.execute(
            "SELECT long_url FROM urls WHERE short_code = ?",
            (short_code,)
        ).fetchone()

        conn.close()

        if result:
            return result[0]

        return None


shortener = URLShortener()


@app.route("/", methods=["GET", "POST"])

def home():

    if request.method == "POST":

        long_url = request.form["url"]

        short_code = shortener.generate_code()

        shortener.save_url(short_code, long_url)

        return f"""
        <h2>Short URL Created!</h2>
        <p>Original URL: {long_url}</p>
        <p>Short URL:
        <a href='/{short_code}'>
        localhost:5000/{short_code}
        </a>
        </p>
        """

    return """
    <h2>Simple URL Shortener</h2>

    <form method="POST">

        <input
            type="text"
            name="url"
            placeholder="Enter URL"
            required
        >

        <button type="submit">
            Shorten
        </button>

    </form>
    """


@app.route("/<short_code>")

def redirect_url(short_code):

    long_url = shortener.get_long_url(short_code)

    if long_url:
        return redirect(long_url)

    return "URL not found"


if __name__ == "__main__":

    init_db()

    app.run(debug=True)
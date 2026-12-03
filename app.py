from flask import Flask, render_template, request

app = Flask(__name__)

CATEGORIES = [
    "All", "Books", "Videos", "PDFs", "Courses",
    "Documentation", "Programming", "Practice"
]

# Starter examples only. Replace or expand these as API integrations are added.
RESOURCES = [
    {
        "title": "Python Tutorial",
        "category": "Documentation",
        "description": "The official Python tutorial for learning the language.",
        "source": "Python.org",
        "url": "https://docs.python.org/3/tutorial/",
        "download_url": None,
        "free": True,
        "tags": ["python", "programming", "beginner"]
    },
    {
        "title": "Free Programming Books",
        "category": "Books",
        "description": "A community-curated collection of freely available programming books.",
        "source": "Ebook Foundation",
        "url": "https://github.com/EbookFoundation/free-programming-books",
        "download_url": None,
        "free": True,
        "tags": ["books", "programming", "computer science"]
    },
    {
        "title": "CS50x: Introduction to Computer Science",
        "category": "Courses",
        "description": "Harvard's introduction to computer science and programming.",
        "source": "Harvard University",
        "url": "https://cs50.harvard.edu/x/",
        "download_url": None,
        "free": True,
        "tags": ["computer science", "programming", "course"]
    },
    {
        "title": "freeCodeCamp",
        "category": "Videos",
        "description": "Free programming tutorials and full-length video courses.",
        "source": "freeCodeCamp",
        "url": "https://www.youtube.com/@freecodecamp",
        "download_url": None,
        "free": True,
        "tags": ["videos", "python", "javascript", "web development"]
    },
    {
        "title": "MDN Web Docs",
        "category": "Documentation",
        "description": "Reference guides and tutorials for HTML, CSS and JavaScript.",
        "source": "MDN",
        "url": "https://developer.mozilla.org/",
        "download_url": None,
        "free": True,
        "tags": ["web development", "html", "css", "javascript"]
    },
    {
        "title": "Project Euler",
        "category": "Practice",
        "description": "Challenging mathematical and computational problems.",
        "source": "Project Euler",
        "url": "https://projecteuler.net/",
        "download_url": None,
        "free": True,
        "tags": ["practice", "math", "programming"]
    }
]


@app.route("/")
def home():
    selected_category = request.args.get("category", "All")
    query = request.args.get("q", "").strip().lower()

    filtered_resources = RESOURCES

    if selected_category != "All":
        filtered_resources = [
            item for item in filtered_resources
            if item["category"] == selected_category
        ]

    if query:
        filtered_resources = [
            item for item in filtered_resources
            if query in " ".join([
                item["title"], item["category"], item["description"],
                item["source"], " ".join(item["tags"])
            ]).lower()
        ]

    return render_template(
        "index.html",
        categories=CATEGORIES,
        resources=filtered_resources,
        selected_category=selected_category,
        query=query,
        total_resources=len(RESOURCES)
    )


@app.errorhandler(404)
def page_not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    # For local development only. For production, use a WSGI server.
    app.run(host="0.0.0.0", port=5000, debug=True)

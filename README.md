# CS Universe

A Flask-based starter website for discovering computer science and technology learning resources.

## Features in this starter
- Responsive dark navy and blue design
- Topic search across the included starter resources
- Separate category filters
- Resource cards with source links
- Download link support when a resource provides an authorized downloadable file
- Basic 404 page
- Ready-to-configure Render deployment files

## Important
This is the first working starter version. Search currently filters the sample resource list in `app.py`; it does **not yet search the entire internet**. The next development step is integrating external APIs (for example, Google Books/Open Library, YouTube Data API and OpenAlex).

The site should only provide direct downloads where the resource owner or licence permits downloading. For copyrighted or access-controlled content, link to the authorized provider instead.

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   python app.py
   ```

5. Open `http://127.0.0.1:5000` in your browser.

## Run on Android with Pydroid 3

1. Install Flask from Pydroid's Pip menu, or run `pip install flask`.
2. Keep the folder structure unchanged.
3. Open `app.py` in Pydroid and press Run.
4. Visit `http://127.0.0.1:5000` in Chrome on the same phone.

## Deploy to Render

1. Push this folder to a GitHub repository.
2. In Render, create a new **Web Service** and connect the repository.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Choose a free or suitable instance plan if available for your account.

## Project structure

```text
CS-Universe/
├── app.py
├── requirements.txt
├── Procfile
├── runtime.txt
├── README.md
├── .gitignore
├── templates/
│   ├── index.html
│   └── 404.html
└── static/
    └── style.css
```

## Customizing starter resources

Edit the `RESOURCES` list in `app.py`. Each item supports:

- `title`
- `category`
- `description`
- `source`
- `url`
- `download_url` (use a direct, authorized download URL or `None`)
- `free`
- `tags`

Available categories are defined in `CATEGORIES`.

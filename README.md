# DayOut — Python migration starter

Original HTML/CSS and browser interactions retained. Flask implements itinerary selection from the existing browser-filtered venue pool and exact common-slot matching. The browser retains a fallback for static GitHub Pages. Other logic and localStorage remain unchanged; no accounts, shared database or secure private budgets are implemented. Synchronous API calls are a prototype bridge and should be replaced with asynchronous calls before production.

## Run locally

```sh
python3 -m pip install -r requirements.txt
python3 app.py
```
Open http://127.0.0.1:5000.

## GitHub
Upload these files to a new repository or branch. GitHub Pages serves index.html only and uses the original JavaScript fallback. To execute Python online, deploy to a Python web host with build command `pip install -r requirements.txt` and start command `gunicorn app:app`.

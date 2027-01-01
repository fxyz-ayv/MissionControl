# Mission Control

A local dashboard for NASA's Astronomy Picture of the Day feed. Browse recent entries, look up a date, and view a media breakdown.

## Run

Requires Python 3.10+ and an internet connection.

```bash
python server.py
```

Open http://127.0.0.1:8000 in your browser. The server requests the public NASA APOD Basic feed. Feed availability depends on NASA's service.

## Test

```bash
python -m unittest discover -v
```

Tests cover date conversion and feed normalization without making network requests.

## Data and attribution

Source: [NASA APOD Basic API guide](https://api.nasa.gov/assets/files/apod/APOD-APIs-and-RSS-info.pdf). Rights vary by image. Follow the credit information on each NASA entry.

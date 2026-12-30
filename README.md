# SoundScope — Spotify Performance Analytics

**A Business Intelligence portfolio project by Finn Pereira**

**[Launch Live Dashboard](https://finnpereira31-dot.github.io/spotify-analytics-dashboard/)**


SoundScope turns a historical music-streaming dataset into an interactive decision-support dashboard for music marketing, artist management and distribution teams. It helps analysts compare streaming demand, identify catalog concentration and understand playlist presence across platforms.

## Dashboard

Open `index.html` in a browser after extracting all files. No installation, server, API key, account or paid service is required. All computations and filters run locally in the browser.

### Views

- **Overview:** total reported Spotify streams, unique recordings, average reported popularity, playlist placements, top tracks, release cohorts and dynamically calculated concentration insights.
- **Artist analytics:** artist-credit stream rankings, catalog representation and contribution to total reported streams.
- **Distribution:** playlist placements across Spotify, Apple Music, Deezer and Amazon Music; Spotify playlist count versus streaming performance with log-transformed Pearson correlation; median reported YouTube views, TikTok views and Spotify playlist reach.
- **Track explorer:** searchable, sortable recording-level results, pagination and filtered CSV export.

All views share filters for track or artist name, release year, explicit content and stream volume.

## Data and methodology

Source: [Most Streamed Spotify Songs 2024](https://www.kaggle.com/datasets/nelgiriyewithana/most-streamed-spotify-songs-2024), by Nidula Elgiriyewithana, dated June 15, 2024. DOI: [10.34740/KAGGLE/DSV/8700156](https://doi.org/10.34740/KAGGLE/DSV/8700156). The source license is **Creative Commons Attribution-ShareAlike 4.0**.

- 4,600 source rows; 4,598 unique recordings after deduplicating repeated ISRCs (retaining the first row).
- Release year parsed from source date; number formatting cleaned; unavailable numeric values kept as null rather than zero.
- Selected metadata fields retained in `data.js`. Some original track/artist labels contain unrecoverable replacement characters; these are displayed as ellipses instead of guessing.
- Missing values are excluded from sums, averages, medians and correlations; metric coverage is displayed.
- Artist credits are grouped exactly as provided, including the original collaboration credit.
- Streams are cumulative snapshot values, not streams received in calendar year 2024.
- Playlist counts are placements summed across recordings, not unique playlists or listeners.
- Spotify popularity is a historical score, not a stream count.
- Release cohorts are not a streaming time series. The sample contains popular tracks and is not representative of the entire Spotify catalog.
- Cross-platform engagement measures have different units and should not be directly added. Correlation is descriptive, not proof that playlist presence causes streams.
- This source does not supply genres or audio features, so no genre, danceability, energy or tempo metrics are invented.

## BI workflow

Data acquisition → Python cleaning and deduplication → data quality checks → dimensional aggregation and KPI definitions → interactive visualization → CSV export → deployment.

## Technology

Python (standard library), CSV, JSON, HTML, CSS, JavaScript, Canvas, GitHub Pages. No third-party runtime dependencies.

## Repository structure

- `index.html` — dashboard layout and styling
- `app.js` — filters, aggregations, chart rendering and export
- `data.js` — cleaned data snapshot
- `prepare_data.py` — reproducible cleaning script
- `README.md` — documentation
- `DATA_LICENSE.md` — data attribution and license

To regenerate the data, download the original CSV or ZIP from the linked Kaggle page, then run `python prepare_data.py path/to/source.zip`. This is optional; the cleaned data is included.

## Publish

Upload the six files at the root of a public GitHub repository named `spotify-analytics-dashboard`. Open Settings → Pages, choose Deploy from a branch, select main and / (root), then Save.

## Developer

**Finn Pereira** · MS in Business Analytics, Virginia Tech
[GitHub](https://github.com/finnpereira31-dot)

Independent educational project. Not affiliated with or endorsed by Spotify.

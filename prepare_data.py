"""Prepare the licensed 2024 Spotify snapshot for the static BI dashboard.
Usage: python prepare_data.py 'Most Streamed Spotify Songs 2024.csv'
       python prepare_data.py source.zip
"""
import csv, io, json, sys, zipfile, re
from datetime import datetime
from pathlib import Path

def number(s):
    try: return int(s.strip().replace(",", ""))
    except (ValueError, AttributeError): return None

def clean(s):
    # Source contains irrecoverable replacement sequences in some text labels.
    return re.sub(r"(?:ï¿½|�)+", "…", s.strip()) or "Unknown"

def prepare(path):
    raw = zipfile.ZipFile(path).read(next(n for n in zipfile.ZipFile(path).namelist() if n.endswith(".csv"))) if zipfile.is_zipfile(path) else Path(path).read_bytes()
    try: content = raw.decode("utf-8-sig")
    except UnicodeDecodeError: content = raw.decode("cp1252")
    source = list(csv.DictReader(io.StringIO(content)))
    seen = set()
    rows = []
    for r in source:
        isrc = r["ISRC"].strip()
        if isrc in seen: continue
        seen.add(isrc)
        year = datetime.strptime(r["Release Date"], "%m/%d/%Y").year
        rows.append([clean(r["Track"]),clean(r["Artist"]),year,number(r["Spotify Streams"]),
            number(r["Spotify Playlist Count"]),number(r["Spotify Playlist Reach"]),
            number(r["Spotify Popularity"]),number(r["YouTube Views"]),number(r["TikTok Views"]),
            number(r["Apple Music Playlist Count"]),number(r["Deezer Playlist Count"]),
            number(r["Amazon Playlist Count"]),number(r["Explicit Track"]),isrc])
    out = {"sourceRows":len(source),"uniqueRows":len(rows),"fields":["track","artist","year","streams","playlists","reach","popularity","youtube","tiktok","apple","deezer","amazon","explicit","isrc"],"rows":rows}
    Path(__file__).with_name("data.js").write_text("window.MUSIC_DATA = "+json.dumps(out,ensure_ascii=True,separators=(",",":"))+";\n",encoding="utf-8")
    print(f"Prepared {len(rows)} unique recordings from {len(source)} source rows.")

if __name__=="__main__": prepare(sys.argv[1])

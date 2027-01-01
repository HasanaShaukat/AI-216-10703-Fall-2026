import csv
from bs4 import BeautifulSoup
from common import DATA, OUT

html = (DATA / "station_notice.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")
print("Title:", soup.title.get_text(strip=True) if soup.title else "No title")
records, rejected = [], []
for i, card in enumerate(soup.select("article.station-card"), start=1):
    heading = card.select_one("h1, h2, h3")
    status = card.select_one(".status")
    station_id = card.get("data-station-id")
    if not station_id or heading is None or status is None:
        rejected.append({"card": i, "reason": "missing required station id, heading, or status"})
        continue
    records.append({"station_id": station_id, "station": heading.get_text(strip=True),
                    "status": status.get_text(strip=True)})
print("Complete cards:", len(records), "Flagged cards:", rejected)
if records:
    with open(OUT / "station_notices.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader(); writer.writerows(records)

"""Print the top 3 problems for each week of the data."""
from datetime import date, timedelta

from reviews import load_reviews, weekly_report

rows = load_reviews()
start = date.fromisoformat(min(r["date"] for r in rows))
end = date.fromisoformat(max(r["date"] for r in rows))
while start <= end:
    print(f"\nWeek starting {start}")
    for p in weekly_report(rows, start.isoformat()):
        print(f"  {p['theme']}: {p['count']} reviews. Example: {p['example']}")
    start += timedelta(days=7)

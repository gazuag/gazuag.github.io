"""Collect Gutendex's list for one language into <lang>-books.json.
Usage: python build_catalog.py es"""
import json, sys, time, urllib.request

lang = sys.argv[1] if len(sys.argv) > 1 else "es"
url = f"https://gutendex.com/books/?languages={lang}"
books = []
while url:
    for attempt in range(1, 6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "personal-language-reader"})
            with urllib.request.urlopen(req, timeout=120) as res:
                data = json.load(res)
            break
        except Exception as e:
            print(f"attempt {attempt} failed: {e}")
            if attempt == 5:
                raise
            time.sleep(10 * attempt)
    books += [{"id": b["id"], "title": b["title"],
               "authors": "; ".join(a["name"] for a in b["authors"]),
               "downloads": b["download_count"]}
              for b in data["results"] if b.get("media_type") == "Text"]
    print(f"{len(books)} of {data['count']}")
    url = data["next"]
    time.sleep(1)

with open(f"{lang}-books.json", "w", encoding="utf-8") as f:
    json.dump(books, f, ensure_ascii=False, separators=(",", ":"))

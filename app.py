import random
from datetime import datetime, timezone

QUOTES = [
    "Small steps every day add up to big results.",
    "Ship fast, learn faster.",
    "Automate the boring stuff.",
    "Done is better than perfect.",
]

def main():
    quote = random.choice(QUOTES)
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Tiny Actions App</title>
  <style>
    body {{ font-family: system-ui, sans-serif; display: grid; place-items: center; height: 100vh; margin: 0; background: #0f172a; color: #f8fafc; }}
    .card {{ background: #1e293b; padding: 2rem 3rem; border-radius: 12px; text-align: center; box-shadow: 0 10px 25px rgba(0,0,0,0.3); }}
    p.time {{ color: #94a3b8; font-size: 0.9rem; margin-top: 1.5rem; }}
  </style>
</head>
<body>
  <div class="card">
    <h1>"{quote}"</h1>
    <p class="time">Last updated by GitHub Actions: {timestamp}</p>
  </div>
</body>
</html>
"""
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Updated index.html with: {quote}")

if __name__ == "__main__":
    main()
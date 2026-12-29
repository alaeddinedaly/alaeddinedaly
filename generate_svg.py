"""Refresh only the public GitHub figures in the profile footer."""

import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

request = Request("https://api.github.com/users/alaeddinedaly")
if token := os.getenv("GH_TOKEN"):
    request.add_header("Authorization", f"Bearer {token}")
with urlopen(request, timeout=20) as response:
    profile = json.load(response)

count = int(profile["public_repos"])
year = int(profile["created_at"][:4])
readme = Path("README.md")
text = readme.read_text(encoding="utf-8")
start, end = "<!-- stats:start -->", "<!-- stats:end -->"
if text.count(start) != 1 or text.count(end) != 1:
    raise ValueError("Expected one stats block")

before, tail = text.split(start)
_, after = tail.split(end)
footer = (
    '<sub><a href="https://github.com/alaeddinedaly?tab=repositories">'
    f'{count} public repositories ↗</a> · On GitHub since {year}</sub>'
)
readme.write_text(f"{before}{start}\n  {footer}\n  {end}{after}", encoding="utf-8")

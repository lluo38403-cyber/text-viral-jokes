"""Viral AI one-line joke: my assistant finished everything."""
from pathlib import Path

# It helped so fast it helped me out of a job.
JOKE = "My AI assistant is so helpful it finished my sentence, my paragraph, and my career — all before I finished my coffee."

destination = Path("/output/entry.txt")
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(JOKE, encoding="utf-8")
print("entry written:", len(JOKE), "characters")

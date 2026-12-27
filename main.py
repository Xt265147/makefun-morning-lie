"""The morning lie: just one message, said every single day."""
from pathlib import Path

line = "I tell myself I'll just check one message with my coffee, knowing the coffee will go cold, the message will have children, and I'll still call it a slow morning."
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")

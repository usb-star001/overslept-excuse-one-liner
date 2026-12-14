from pathlib import Path

# Deadpan dream-snooze: the alarm failed because the snooze felt binding.
LINE = "My alarm rang in my dream. I snoozed it in my dream. My brain honored the paperwork."

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()

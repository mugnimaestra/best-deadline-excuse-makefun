from pathlib import Path

EXCUSE = (
    'Sorry I missed the deadline, but I told my barber "a little shorter" '
    "at lunch and had to grieve in my car until five."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()

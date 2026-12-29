"""Umbrella-chorus dispatch for a three-year headphone resident."""

from pathlib import Path

RAINY_COMMUTE_ANTHEM = (
    "'Africa' by Toto has lived in my headphones for three years: "
    "I loop it on every rainy commute, sing the chorus to my umbrella, "
    "and never skip \u2014 the rains must be blessed on schedule."
)
MAX_CHARS = 200


def inspect_the_loop(candidate: str) -> list[str]:
    """Return every reason the commute anthem is not ready to ship."""
    complaints: list[str] = []
    if not 1 <= len(candidate) <= MAX_CHARS:
        complaints.append(f"length {len(candidate)} outside 1-{MAX_CHARS}")
    if "\n" in candidate or "\r" in candidate:
        complaints.append("entry must stay on one line")
    if "'Africa' by Toto" not in candidate:
        complaints.append("the Toto title card went missing")
    if "umbrella" not in candidate:
        complaints.append("nobody is singing to the umbrella anymore")
    if "three years" not in candidate or "rainy commute" not in candidate:
        complaints.append("the three-year rainy-commute streak must stay explicit")
    return complaints


def choose_drop_zone() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return primary
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    problems = inspect_the_loop(RAINY_COMMUTE_ANTHEM)
    if problems:
        raise SystemExit("Entry rejected: " + "; ".join(problems))
    destination = choose_drop_zone() / "entry.txt"
    destination.write_text(RAINY_COMMUTE_ANTHEM + "\n", encoding="utf-8")
    print(f"Wrote {len(RAINY_COMMUTE_ANTHEM)} characters to {destination}")
    print(RAINY_COMMUTE_ANTHEM)


if __name__ == "__main__":
    main()

from datetime import date
from pathlib import Path
import re

START_DATE = date(2023, 3, 17)
README = Path(__file__).resolve().parent.parent / "README.md"


def experience_label(today: date) -> str:
    years = (
        today.year
        - START_DATE.year
        - ((today.month, today.day) < (START_DATE.month, START_DATE.day))
    )
    return f"{years}+ years"


def main() -> None:
    label = experience_label(date.today())
    content = README.read_text(encoding="utf-8")
    updated = re.sub(
        r"<!--EXP-->.*?<!--/EXP-->",
        f"<!--EXP-->{label}<!--/EXP-->",
        content,
        flags=re.DOTALL,
    )
    if updated != content:
        README.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()

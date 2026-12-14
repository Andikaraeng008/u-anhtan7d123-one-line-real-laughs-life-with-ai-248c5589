# Life With AI Assistants, Pilihan 3 (105 chars, gate max 140).
# Verified locally: two runs byte-identical.
# The moment: saying "never mind" after the AI already wrote the essay,
# then apologising to the phone.
from pathlib import Path

LINE = "Living with an AI means apologising to my phone for saying 'never mind' after it already wrote the essay."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "gate: 1-140 chars"
    assert "\n" not in LINE and LINE.strip(), "gate: one non-empty line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

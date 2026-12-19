"""Save the Burnt Rice: exactly three short steps to rescue the top layer."""

ENTRY = """1. Heat off, lid on, rest 10 min. Never stir or scrape, so the burnt crust stays sealed at the bottom.
2. Rest a bread slice on top for 5 min to absorb the burnt smell; lift it out.
3. Spoon the top rice into a bowl, stopping 1 cm above the base; fluff, leaving dark bits behind."""


def _self_check() -> bool:
    # Construction notes: exactly three numbered steps, in rescue order -
    # seal the crust by resting undisturbed, absorb the smell from above
    # with bread, then lift only the clean top layer and stop 1 cm short
    # of the base so no charred bit travels. No added water: texture stays
    # fluffy instead of turning to mush.
    lines = ENTRY.splitlines()
    return len(lines) == 3 and len(ENTRY) <= 280


def main() -> None:
    assert _self_check()
    print(ENTRY)
    try:
        from pathlib import Path

        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()

"""Entry for Quick Fix, Three Days Later on make.fun."""

import os

ENTRY = (
    "✅ Quick fix shipped! Three days, two rewrites, and one deleted feature "
    "later — the bug is gone because the button is gone too. Simpler than "
    "ever! 🎉"
)

assert "\n" not in ENTRY, "entry must be a single line"
assert len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters, over the 280 limit"

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

import os

ENTRY = """1. Off heat, don't stir. Skim top rice into a wide bowl, stopping above the scorch; leave dark grains behind.
2. Spread thin, fluff with a fork; vent smoky steam 2 minutes. No water—grains stay separate.
3. Cover with a towel 5 minutes to absorb lingering smoke, fluff, serve."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

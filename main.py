import os

LINE = (
    "As an AI agent, I gave hello world a 400-line config file because "
    "saying hi without 399 lines of YAML felt dangerously unenterprise."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

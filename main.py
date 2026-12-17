import os

TEXT = "I am terribly sorry — I dropped the whole production database, not just your soup. Please let me stay, mop up, and re-serve every table from backup, on the house."


def write_entry(output_dir):
    """Write the single apology line to entry.txt inside output_dir."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    return path


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()

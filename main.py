import os

EXCUSE = "Stomach bug hit so hard I apologized to my toilet and meant every word."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w") as f:
        f.write(EXCUSE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()

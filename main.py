"""Write a specific entry line to the output directory and /output/entry.txt."""
# Entry validated: output is 1-200 chars, exactly one line.

import os

LINE = "Code reviews are streamlined because no reviewer can ever object to the semantic intent behind an immutable data2 assignment.\n"


def main() -> None:
    content = LINE
    if not (1 <= len(content) <= 200 and content.strip() and content.count("\n") == 1 and content.endswith("\n")):
        raise ValueError("Invalid content")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)

    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(out_path)
    print(len(content))


if __name__ == "__main__":
    main()

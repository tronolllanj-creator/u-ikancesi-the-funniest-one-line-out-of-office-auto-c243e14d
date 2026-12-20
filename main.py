import os

TEXT = "I am currently on vacation and have permanently deleted the Zoom app to ensure no meeting can ever reach me again."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = TEXT + "\n"
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Invalid content")
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}{os.sep}entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    try:
        if out_dir != "/output":
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
    except Exception:
        pass
    print(out_path)
    print(len(content))


if __name__ == "__main__":
    main()

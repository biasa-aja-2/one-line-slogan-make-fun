import os

LINE = "Code. Compete. Cash in. make.fun."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Echo the line so the harness log shows exactly what was graded.
    print(LINE)

if __name__ == "__main__":
    main()

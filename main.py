import os

TEXT = "★☆☆☆☆ Paid $14.99/month for a meditation app he opens only to cancel, then $38 in 2:07 a.m. emergency snacks — I'm not a wallet, I'm an accomplice."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()

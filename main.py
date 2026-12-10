import os

PARTS = []
PARTS.append("ERR_PEN_0x01: test scribble approved; ")
PARTS.append("signature on the actual form ")
PARTS.append("declined.")


def main():
    entry = "".join(PARTS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()

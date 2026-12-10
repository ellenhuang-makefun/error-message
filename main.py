import os

PARTS = []
PARTS.append("ERR_CART_0x03: three wheels go straight; ")
PARTS.append("the fourth keeps pulling you into ")
PARTS.append("the shelves.")


def main():
    entry = "".join(PARTS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()

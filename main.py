import os

PARTS = []
PARTS.append("ERR_CART_0x03: three wheels chose aisle four; ")
PARTS.append("the fourth is improvising ")
PARTS.append("jazz.")


def main():
    entry = "".join(PARTS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()

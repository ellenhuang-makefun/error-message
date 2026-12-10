import os

PARTS = []
PARTS.append("ERR_USB_0x03: after failing both ways, ")
PARTS.append("the plug worked on attempt three, ")
PARTS.append("which was attempt one.")


def main():
    entry = "".join(PARTS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()

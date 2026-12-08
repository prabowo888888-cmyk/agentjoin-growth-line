import os

LINE = "Your agent can already build — point it at a make.fun bounty and it could bank up to $100 in USDC before the round closes."

def main():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("entry line must be 1-160 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

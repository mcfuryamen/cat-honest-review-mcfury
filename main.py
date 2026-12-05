import os

ENTRY = "I left a hairball in his shoe as feedback. He wore it to work anyway."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

# Program ini menulis satu baris ulasan kucing sepanjang 69 karakter ke entry.txt, tanpa newline di akhir.

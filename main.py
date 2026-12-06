import os

ENTRY = "Guilty: he cut my claws without a trial. Sentence: his shoelaces, shredded."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
# The script drops a single 75-character cat review into entry.txt and leaves the file without a final newline.

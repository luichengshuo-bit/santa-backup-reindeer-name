"""Writes the winning one-line Santa's backup reindeer name to entry.txt."""

import os

ENTRY_TEXT = "Actuary-Bill"

def main():
    output_dirs = ["/output", "."]
    written = False
    
    for d in output_dirs:
        try:
            os.makedirs(d, exist_ok=True)
            file_path = os.path.join(d, "entry.txt")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(ENTRY_TEXT)
            written = True
            break
        except OSError:
            continue
            
    if not written:
        # Fallback if directories are completely restricted
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()

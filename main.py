import os

ENTRY_TEXT = "The 'Accept cookies' button is billboard-sized; 'Reject all' hides behind a menu, a submenu, and your will to live."

def main():
    assert 1 <= len(ENTRY_TEXT) <= 140, "ENTRY_TEXT length must be between 1 and 140 characters"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()

import os

def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "entry.txt")
    text = "The 'Accept cookies' button is billboard-sized; 'Reject all' hides behind a menu, a submenu, and your will to live."
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()

import os
import shutil

OUTPUT_FILE = "blacklistdisposableemail.txt"
BACKUP_FILE = OUTPUT_FILE + ".bak"


def backup_output_file():
    if os.path.exists(OUTPUT_FILE):
        try:
            shutil.move(OUTPUT_FILE, BACKUP_FILE)
            print(f"[INFO] Backup created: {BACKUP_FILE}")
        except Exception as e:
            print(f"[ERROR] Failed to backup file: {e}")
            exit(1)


def load_urls_from_files():
    url_dict = {}
    total_processed = 0

    for file in os.listdir("."):
        if file.endswith(".txt"):  # include original output file as well
            try:
                with open(file, "r", encoding="utf-8") as f:
                    for line in f:
                        url = line.strip()
                        if not url:
                            continue

                        total_processed += 1
                        url_dict[url] = True

            except Exception as e:
                print(f"[ERROR] Failed reading {file}: {e}")

    return url_dict, total_processed


def write_output(url_dict):
    try:
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            for url in sorted(url_dict.keys()):
                f.write(url + "\n")
    except Exception as e:
        print(f"[ERROR] Failed writing output file: {e}")


def main():
    print("[INFO] Starting processing...\n")

    # Step 1: Backup existing output file
    backup_output_file()

    # Step 2: Load all TXT files (including old output now renamed to .bak)
    url_dict, total_processed = load_urls_from_files()

    unique_count = len(url_dict)
    duplicates_removed = total_processed - unique_count

    # Step 3: Write fresh output
    write_output(url_dict)

    print("\n[DONE] Processing complete.\n")
    print(f"Total URLs processed     : {total_processed}")
    print(f"Duplicates removed       : {duplicates_removed}")
    print(f"Final unique URLs count  : {unique_count}")
    print(f"Output file              : {OUTPUT_FILE}")
    print(f"Backup file              : {BACKUP_FILE}")


if __name__ == "__main__":
    main()
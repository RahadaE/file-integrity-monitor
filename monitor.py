import os
import hashlib
import json
import time
from datetime import datetime

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Folder to monitor
FOLDER_TO_MONITOR = "test_folder"

# Files
HASH_FILE = "hashes.json"
LOG_FILE = "logs.txt"


# --------------------------------
# Calculate SHA-256 Hash
# --------------------------------
def calculate_hash(file_path):

    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:

            while chunk := file.read(4096):
                sha256.update(chunk)

        return sha256.hexdigest()

    except Exception as e:
        print(f"Error hashing {file_path}: {e}")
        return None


# --------------------------------
# Load Old Hashes
# --------------------------------
def load_old_hashes():

    if os.path.exists(HASH_FILE):

        try:
            with open(HASH_FILE, "r") as file:
                return json.load(file)

        except json.JSONDecodeError:
            return {}

    return {}


# --------------------------------
# Save Hashes
# --------------------------------
def save_hashes(hashes):

    with open(HASH_FILE, "w") as file:
        json.dump(hashes, file, indent=4)


# --------------------------------
# Logging
# --------------------------------
def write_log(message):

    with open(LOG_FILE, "a") as log:
        log.write(f"{datetime.now()} - {message}\n")


# --------------------------------
# Event Handler
# --------------------------------
class MonitorHandler(FileSystemEventHandler):

    def on_modified(self, event):

        if event.is_directory:
            return

        file_path = event.src_path

        current_hash = calculate_hash(file_path)

        if current_hash is None:
            return

        old_hashes = load_old_hashes()

        # Modified file
        if file_path in old_hashes:

            if old_hashes[file_path] != current_hash:

                alert = f"WARNING: {os.path.basename(file_path)} was modified!"

                print(alert)

                write_log(alert)

        # New file
        else:

            alert = f"NEW FILE DETECTED: {os.path.basename(file_path)}"

            print(alert)

            write_log(alert)

        # Update hashes
        old_hashes[file_path] = current_hash

        save_hashes(old_hashes)

    def on_deleted(self, event):

        if event.is_directory:
            return

        file_path = event.src_path

        old_hashes = load_old_hashes()

        if file_path in old_hashes:

            alert = f"FILE DELETED: {os.path.basename(file_path)}"

            print(alert)

            write_log(alert)

            del old_hashes[file_path]

            save_hashes(old_hashes)


# --------------------------------
# Initial Baseline Creation
# --------------------------------
def create_baseline():

    hashes = {}

    for filename in os.listdir(FOLDER_TO_MONITOR):

        file_path = os.path.join(FOLDER_TO_MONITOR, filename)

        if os.path.isfile(file_path):

            file_hash = calculate_hash(file_path)

            if file_hash:

                hashes[file_path] = file_hash

    save_hashes(hashes)

    print("Baseline created successfully.")


# --------------------------------
# Main Program
# --------------------------------
if __name__ == "__main__":

    print("Starting Real-Time File Integrity Monitor...")
    print("Monitoring folder:", FOLDER_TO_MONITOR)

    create_baseline()

    event_handler = MonitorHandler()

    observer = Observer()

    observer.schedule(event_handler, FOLDER_TO_MONITOR, recursive=False)

    observer.start()

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:

        observer.stop()

        print("\nMonitoring stopped.")

    observer.join()
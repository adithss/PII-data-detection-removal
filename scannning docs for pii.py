import os
import re
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pdf_extract import extract_text_and_tables
from pymupdf import EmptyFileError  # Import specific error class from PyMuPDF
from sensitive_PII_patterns_keywords import sensitive_patterns

class PiiScanHandler(FileSystemEventHandler):
    def __init__(self, base_path, output_file, deleted_file_log):
        self.base_path = base_path
        self.output_file = output_file
        self.deleted_file_log = deleted_file_log
        self.processed_files = {}
        self.scan_existing_files()
        self.recent_events = {}  # To store recent events and avoid duplicates

    def scan_existing_files(self):
        with open(self.output_file, 'w') as output:
            for root, _, files in os.walk(self.base_path):
                for file_name in files:
                    if file_name.lower().endswith('.pdf'):
                        file_path = os.path.join(root, file_name)
                        self.process(file_path, output=output)

    def process(self, file_path, output=None):
        try:
            print(f"Processing file: {file_path}")
            # Check if file has been processed recently
            if self.is_recently_processed(file_path):
                return

            # Extract text and tables from PDF
            text, tables, _ = extract_text_and_tables(file_path)
            # Check for PII in text
            found_pii = False
            for patterns in sensitive_patterns.values():
                for pattern in patterns:
                    if re.search(pattern, text):
                        print(f"PII found in file: {file_path}")
                        if output:
                            output.write(f"{os.path.basename(file_path)}\n")
                        found_pii = True
                        break
                if found_pii:
                    break

            # Record this file as processed
            self.record_processed(file_path)
        except EmptyFileError:
            print(f"Skipping empty file: {file_path}")
        except Exception as e:
            print(f"Error processing {file_path}: {e}")

    def is_recently_processed(self, file_path):
        # Check if file has been processed in the last 2 seconds
        if file_path in self.processed_files:
            timestamp = self.processed_files[file_path]
            if time.time() - timestamp < 2:
                return True
        return False

    def record_processed(self, file_path):
        # Record the current timestamp for this file
        self.processed_files[file_path] = time.time()

    def on_modified(self, event):
        if not event.is_directory and event.src_path.lower().endswith('.pdf'):
            # Add a delay to ensure the event is processed once
            time.sleep(1)
            if self.is_recent_event(event.src_path):
                return
            print(f"Modified file detected: {event.src_path}")
            self.process(event.src_path, output=open(self.output_file, 'a'))

    def on_created(self, event):
        if not event.is_directory and event.src_path.lower().endswith('.pdf'):
            # Add a delay to ensure the event is processed once
            time.sleep(1)
            if self.is_recent_event(event.src_path):
                return
            print(f"New file detected: {event.src_path}")
            self.process(event.src_path, output=open(self.output_file, 'a'))

    def on_deleted(self, event):
        if not event.is_directory and event.src_path.lower().endswith('.pdf'):
            file_name = os.path.basename(event.src_path)
            print(f"Deleted file detected: {file_name}")

            # Remove the file from files_with_pii.txt
            with open(self.output_file, 'r') as output:
                lines = output.readlines()
            with open(self.output_file, 'w') as output:
                for line in lines:
                    if line.strip() != file_name:
                        output.write(line)

            # Add the file to deleted_files.txt
            with open(self.deleted_file_log, 'a') as deleted_log:
                deleted_log.write(f"{file_name}\n")

    def is_recent_event(self, file_path):
        # Check if an event for the file was triggered recently to avoid duplicates
        current_time = time.time()
        if file_path in self.recent_events:
            last_event_time = self.recent_events[file_path]
            if current_time - last_event_time < 2:  # 2 seconds debounce time
                return True
        self.recent_events[file_path] = current_time
        return False

def scan_files_for_pii_realtime(base_path, output_file, deleted_file_log):
    event_handler = PiiScanHandler(base_path, output_file, deleted_file_log)
    observer = Observer()
    observer.schedule(event_handler, path=base_path, recursive=True)
    observer.start()
    print(f"Started monitoring {base_path} for changes...")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

# Example usage:
if __name__ == "__main__":
    base_path = r'C:\\Users\\abhig\\OneDrive\\Desktop\\testing'
    output_file = 'files_with_pii.txt'
    deleted_file_log = 'deleted_files.txt'
    scan_files_for_pii_realtime(base_path, output_file, deleted_file_log)
    print("Real-time scanning stopped.")

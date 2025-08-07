import os
import time
import win32file
import win32con
import threading
import subprocess
from shutil import copy2
from encrypt import encrypt_files
from decrypt import decrypt_files

ACTIONS = {
    1: "Created",
    2: "Deleted",
    3: "Updated",
    4: "Renamed from something",
    5: "Renamed to something"
}

usb_connected = False
drive_letter = ""
monitoring_thread = None
monitoring_stop_event = threading.Event()
last_action_time = {}
debounce_delay = 1
deleted_files = set()

def list_files(directory):
    files_list = []
    try:
        for root, _, files in os.walk(directory):
            for file in files:
                files_list.append(os.path.join(root, file))
    except Exception as e:
        print(f"Error listing files in {directory}: {str(e)}")
    return files_list

def extract_file_names(files_list):
    return [os.path.basename(file) for file in files_list]

def delete_file(file_path, max_attempts=3, retry_delay=1):
    attempt = 0
    while attempt < max_attempts:
        try:
            os.remove(file_path)
            print(f"Deleted file: {file_path}")
            deleted_files.add(file_path)
            update_deleted_files_list(file_path)  # Update deleted_files.txt
            return True
        except Exception as e:
            print(f"Error deleting file {file_path}: {str(e)}")
            attempt += 1
            time.sleep(retry_delay)
    return False

def update_deleted_files_list(file_path):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    deleted_files_list_path = os.path.join(script_dir, "deleted_files.txt")
    with open(deleted_files_list_path, 'a') as deleted_file_list:
        deleted_file_list.write(file_path + '\n')

def get_usb_drive_letter():
    try:
        output = subprocess.check_output("wmic logicaldisk where drivetype=2 get caption", shell=True)
        lines = output.decode().split()
        if len(lines) > 1:
            return lines[1]
    except Exception as e:
        print(f"Error getting USB drive letter: {str(e)}")
    return None

def check_usb():
    global usb_connected, drive_letter, monitoring_thread, monitoring_stop_event
    while True:
        new_drive_letter = get_usb_drive_letter()
        if new_drive_letter and not usb_connected:
            drive_letter = new_drive_letter
            print(f"Your USB label: {drive_letter} is connected")
            usb_connected = True
            print("Starting encryption process.")
            encrypt_files()
            print("Encryption process started. Now starting monitoring and file matching.")
            monitoring_stop_event.clear()
            monitoring_thread = threading.Thread(target=monitor_usb, args=(drive_letter,))
            monitoring_thread.start()
            perform_matching_and_deletion()
        elif not new_drive_letter and usb_connected:
            print("Your USB has been removed")
            usb_connected = False
            decrypt_files(r"C:\Users\abhig\OneDrive\Desktop\testing", "pass")
            cleanup_files()
            monitoring_stop_event.set()
            if monitoring_thread is not None:
                monitoring_thread.join()
           
            break
        time.sleep(1)

def monitor_usb(drive_letter):
    path_to_watch = f"{drive_letter}\\"
    print(f"Monitoring {path_to_watch} for changes...")

    try:
        hDir = win32file.CreateFile(
            path_to_watch,
            win32con.GENERIC_READ,
            win32file.FILE_SHARE_READ | win32file.FILE_SHARE_WRITE | win32file.FILE_SHARE_DELETE,
            None,
            win32con.OPEN_EXISTING,
            win32file.FILE_FLAG_BACKUP_SEMANTICS,
            None
        )
    except Exception as e:
        print(f"Failed to create handle for {path_to_watch}: {e}")
        return

    while not monitoring_stop_event.is_set():
        try:
            results = win32file.ReadDirectoryChangesW(
                hDir,
                1024 * 8,
                True,
                win32con.FILE_NOTIFY_CHANGE_FILE_NAME |
                win32con.FILE_NOTIFY_CHANGE_DIR_NAME |
                win32con.FILE_NOTIFY_CHANGE_ATTRIBUTES |
                win32con.FILE_NOTIFY_CHANGE_SIZE |
                win32con.FILE_NOTIFY_CHANGE_LAST_WRITE |
                win32con.FILE_NOTIFY_CHANGE_SECURITY,
                None,
                None
            )
            current_time = time.time()
            for action, file in results:
                full_filename = os.path.join(path_to_watch, file)
                action_type = ACTIONS.get(action, "Unknown")

                if full_filename not in last_action_time:
                    last_action_time[full_filename] = 0

                if current_time - last_action_time[full_filename] > debounce_delay:
                    print(f"Action: {action_type} - File: {full_filename}")
                    last_action_time[full_filename] = current_time

                    if action_type == "Created":
                        print("File matching restarted")
                        perform_matching_and_deletion()
                    elif action_type == "Deleted":
                        deleted_files.add(full_filename)
                        update_deleted_files_list(full_filename)

        except Exception as e:
            print(f"Error monitoring {path_to_watch}: {e}")
        time.sleep(1)

    win32file.CloseHandle(hDir)

def duplicate_file(file_path, destination_folder, max_attempts=3, retry_delay=1):
    attempt = 0
    while attempt < max_attempts:
        try:
            os.makedirs(destination_folder, exist_ok=True)
            destination_path = os.path.join(destination_folder, os.path.basename(file_path))
            if os.path.exists(file_path):
                time.sleep(1)
                copy2(file_path, destination_path)
                print(f"Duplicated file: {file_path} to {destination_path}")
                return True
            else:
                print(f"File {file_path} does not exist to duplicate.")
                return False
        except Exception as e:
            print(f"Error duplicating file {file_path}: {str(e)}")
            attempt += 1
            time.sleep(retry_delay)
    
    print(f"Failed to duplicate file after {max_attempts} attempts: {file_path}")
    return False

def perform_matching_and_deletion():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    files_list_path = os.path.join(script_dir, "files_with_pii.txt")
    deleted_files_list_path = os.path.join(script_dir, "deleted_files.txt")
    dummy_folder_path = r"C:\Users\abhig\OneDrive\Desktop\testing"

    if not os.path.exists(deleted_files_list_path):
        print(f"Error: File '{deleted_files_list_path}' not found. Creating an empty file.")
        open(deleted_files_list_path, 'a').close()

    if not os.path.exists(files_list_path):
        print(f"Error: File '{files_list_path}' not found.")
        return

    with open(files_list_path, "r") as file_list:
        files_with_pii = [line.strip() for line in file_list]

    with open(deleted_files_list_path, "r") as deleted_file_list:
        deleted_files_with_pii = [line.strip() for line in deleted_file_list]

    usb_drive_path = f"{drive_letter}\\"
    usb_files = list_files(usb_drive_path)
    usb_file_names = extract_file_names(usb_files)

    matching_file_names = set(files_with_pii).intersection(usb_file_names)
    if matching_file_names:
        print("Matching files found in both local storage and USB drive:")
        for name in matching_file_names:
            print(name)
            matching_file_path = os.path.join(usb_drive_path, name)
            delete_file(matching_file_path)
    else:
        print("No matching files found between local storage and USB drive.")

    matching_deleted_file_names = set(deleted_files_with_pii).intersection(usb_file_names)
    if matching_deleted_file_names:
        print("Matching deleted files found in USB drive:")
        for name in matching_deleted_file_names:
            print(name)
            matching_file_path = os.path.join(usb_drive_path, name)
            if duplicate_file(matching_file_path, dummy_folder_path):
                print(f"Successfully duplicated deleted file: {matching_file_path} to {dummy_folder_path}")
                delete_file(matching_file_path)
            else:
                print(f"Failed to duplicate deleted file: {matching_file_path}")
    else:
        print("No matching deleted files found in USB drive.")

def cleanup_files():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    files_to_delete = ["files_with_pii.txt", "deleted_files.txt"]
    for file_name in files_to_delete:
        file_path = os.path.join(script_dir, file_name)
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
                print(f"Deleted file: {file_path}")
            except Exception as e:
                print(f"Error deleting file {file_path}: {str(e)}")
        else:
            print(f"File not found: {file_path}")

if __name__ == "__main__":
    check_usb()
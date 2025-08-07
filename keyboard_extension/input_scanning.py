import time
from pynput import keyboard

sequence = []
pattern_detected = False

def get_input_content():
    # Function to retrieve the content of the input box (mock implementation)
    # Replace this with actual code to retrieve the input content
    return ''.join(sequence)

def check_pattern(seq):
    global pattern_detected
    input_str = ''.join(seq)
    if "8433" in input_str:
        if not pattern_detected:
            print("Pattern '8433' detected!")
            pattern_detected = True
    else:
        if pattern_detected:
            pattern_detected = False

def periodic_check():
    while True:
        input_content = get_input_content()
        check_pattern(input_content)
        time.sleep(1)  # Poll every second

# Start the periodic check in a separate thread or process
import threading
check_thread = threading.Thread(target=periodic_check)
check_thread.start()

# Key press event handling (optional, if needed)
def on_press(key):
    try:
        if key.char is not None:
            sequence.append(key.char)
    except AttributeError:
        if key == keyboard.Key.space:
            sequence.append(' ')
        elif key == keyboard.Key.backspace:
            if sequence:
                sequence.pop()

def on_release(key):
    if key == keyboard.Key.esc:
        print('Exiting...')
        return False

# Start listening to keyboard events
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()


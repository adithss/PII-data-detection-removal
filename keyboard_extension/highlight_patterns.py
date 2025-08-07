from pynput import keyboard
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from nlp import sensitive_PII_data

# Initialize an empty list to store the sequence and a cursor index
sequence = []
cursor_position = 0

def on_press(key):
    global cursor_position

    try:
        if key.char is not None:
            # Insert the character at the current cursor position
            sequence.insert(cursor_position, key.char)
            cursor_position += 1  # Move the cursor right after insertion
    except AttributeError:
        if key == keyboard.Key.space:
            sequence.insert(cursor_position, ' ')
            cursor_position += 1
        elif key == keyboard.Key.backspace:
            if cursor_position > 0:
                cursor_position -= 1
                sequence.pop(cursor_position)  # Remove the character before the cursor
        elif key == keyboard.Key.left:
            # Move cursor left
            if cursor_position > 0:
                cursor_position -= 1
        elif key == keyboard.Key.right:
            # Move cursor right
            if cursor_position < len(sequence):
                cursor_position += 1
        elif key == keyboard.Key.enter:
            # Handle enter key but do not clear the sequence
            print("Enter key pressed. Current sequence remains unchanged.")
    
    print(sequence)

    # Rescan the entire input sequence for patterns
    check_pattern(sequence)

def check_pattern(seq):
    # Convert list to a string and check for patterns
    input_str = ''.join(seq)
    detected_patterns = sensitive_PII_data(input_str)
    
    if detected_patterns:
        highlighted_str = highlight_patterns(input_str, detected_patterns)
        print(f"Highlighted Input: {highlighted_str}")

def highlight_patterns(input_str, patterns):
    highlighted_str = input_str
    for pattern in patterns:
        highlighted_str = highlighted_str.replace(pattern, f"**{pattern}**")
    return highlighted_str

def on_release(key):
    if key == keyboard.Key.esc:
        print('Exiting...')
        return False

# Start listening to keyboard events
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()

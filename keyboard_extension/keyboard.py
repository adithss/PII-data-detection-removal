from pynput import keyboard
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from nlp import sensitive_PII_data


# Initialize an empty list to store the sequence
sequence = []

def on_press(key):
    try:
        if key.char is not None:
            # Append the character to the sequence
            sequence.append(key.char)
    except AttributeError:
        if key == keyboard.Key.space:
            sequence.append(' ')
        elif key == keyboard.Key.backspace:
            if sequence:
                sequence.pop()  # Remove the last character if the list is not empty
        elif key == keyboard.Key.left:
            # Handle left arrow key movement if needed
            pass  # You can implement cursor logic here if needed
        elif key == keyboard.Key.right:
            # Handle right arrow key movement if needed
            pass  # You can implement cursor logic here if needed

    # Rescan the entire input sequence for patterns
    check_pattern(sequence)

def check_pattern(seq):
    # Convert list to a string and check for patterns
    input_str = ''.join(seq)
    print(sensitive_PII_data(input_str))
        

def on_release(key):
    if key == keyboard.Key.esc:
        print('Exiting...')
        return False

# Start listening to keyboard events
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()

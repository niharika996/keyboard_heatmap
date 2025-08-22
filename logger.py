from pynput import keyboard
import json, os

key_log_file = "key_log.json"
key_counts = {}

# Load existing log if available
if os.path.exists(key_log_file):
    with open(key_log_file, "r") as f:
        try:
            key_counts = json.load(f)
        except json.JSONDecodeError:
            key_counts = {}

def on_press(key):
    global key_counts

    try:
        k = key.char  # normal key
    except AttributeError:
        k = str(key)  # special key like Key.space

    # Exit gracefully if Esc is pressed
    if k == 'Key.esc':
        print("Exiting logger... ✅")
        return False  # stops listener

    # Count key usage
    key_counts[k] = key_counts.get(k, 0) + 1

    # Print to console (so you see it’s working)
    print(f"Key {k} pressed, total: {key_counts[k]}")

    # Save to file
    with open(key_log_file, "w") as f:
        json.dump(key_counts, f)

with keyboard.Listener(on_press=on_press) as listener:
    print("🎹 Keyboard logger started. Press ESC to stop.\n")
    listener.join()

import json
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Load logged data
with open("key_log.json", "r") as f:
    key_counts = json.load(f)

# Define a simple QWERTY keyboard layout (rows of keys)
keyboard_layout = [
    ["`", "1","2","3","4","5","6","7","8","9","0","-","="],
    ["q","w","e","r","t","y","u","i","o","p","[","]"],
    ["a","s","d","f","g","h","j","k","l",";","'"],
    ["z","x","c","v","b","n","m",",",".","/"]
]

# Normalize counts for coloring
max_count = max(key_counts.values()) if key_counts else 1

fig, ax = plt.subplots(figsize=(12,6))
ax.set_xlim(0, 14)
ax.set_ylim(0, 5)
ax.axis("off")

# Draw keys row by row
for row_idx, row in enumerate(keyboard_layout):
    for col_idx, key in enumerate(row):
        x, y = col_idx, 4 - row_idx  # position (row reversed so top is row 0)

        # Get key press count (default 0)
        count = key_counts.get(key, 0)

        # Color intensity (lighter = less used, darker = more used)
        intensity = count / max_count
        color = (1-intensity, 1-intensity, 1)  # bluish heatmap

        # Draw rectangle for key
        rect = patches.Rectangle((x, y), 1, 1, facecolor=color, edgecolor="black")
        ax.add_patch(rect)

        # Add key label
        ax.text(x+0.5, y+0.5, key, ha="center", va="center", fontsize=12, color="black")

plt.title("Keyboard Heatmap (Key Usage Frequency)", fontsize=16)
plt.show()

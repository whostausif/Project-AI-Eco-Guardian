# AI EcoGuardian - Smart Waste Sorting and Eco Score App
# Helps users sort waste and keep track of their eco-friendly points.

import tkinter as tk
import math
from collections import defaultdict

# Examples of waste items and their correct bins
waste_data = [
    ("plastic bottle", "Recycle"), ("water bottle", "Recycle"),
    ("glass jar", "Recycle"), ("soda can", "Recycle"),
    ("newspaper", "Recycle"), ("cardboard box", "Recycle"),
    ("paper bag", "Recycle"), ("metal can", "Recycle"),
    ("banana peel", "Compost"), ("apple core", "Compost"),
    ("orange peel", "Compost"), ("vegetable scraps", "Compost"),
    ("bread crust", "Compost"), ("egg shell", "Compost"),
    ("tea leaves", "Compost"), ("leaves grass", "Compost"),
    ("chip packet", "Trash"), ("plastic bag", "Trash"),
    ("old toothbrush", "Trash"), ("broken toy", "Trash"),
    ("dirty tissue", "Trash"), ("candy wrapper", "Trash"),
    ("cigarette", "Trash"), ("diaper", "Trash"),
]

# Count the words to help the program make predictions
word_count = defaultdict(lambda: defaultdict(int))
bin_count = defaultdict(int)
vocab = set()

for text, label in waste_data:
    bin_count[label] += 1

    for word in text.split():
        word_count[label][word] += 1
        vocab.add(word)


# Guess the correct bin using the Naive Bayes method
def predict(text):
    words = text.lower().split()

    # Check whether the waste item is unknown
    if not any(word in vocab for word in words):
        return "Unknown"

    best, best_score = "Trash", -999999

    for label in bin_count:
        score = math.log(bin_count[label] / len(waste_data))
        total = sum(word_count[label].values())

        for word in words:
            score += math.log(
                (word_count[label].get(word, 0) + 1)
                / (total + len(vocab))
            )

        if score > best_score:
            best, best_score = label, score

    return best


# Points for each type of waste
points = {"Recycle": 10, "Compost": 8, "Trash": 2}
score = 0
last_bin = None

# Set up the main app window
root = tk.Tk()
root.title("AI EcoGuardian")
root.geometry("380x380")
root.configure(bg="#e8f5e9")

# Add the app title and a short instruction
tk.Label(
    root,
    text="🌍 AI EcoGuardian",
    font=("Arial", 20, "bold"),
    bg="#e8f5e9",
    fg="#2e7d32"
).pack(pady=10)

tk.Label(
    root,
    text="Type your waste item:",
    bg="#e8f5e9"
).pack()

# Let the user type the name of a waste item
entry = tk.Entry(root, font=("Arial", 14), width=22)
entry.pack(pady=5)

# Show the result after checking an item
result = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    bg="#e8f5e9",
    wraplength=340
)
result.pack(pady=10)

# Display the user's current eco score
score_label = tk.Label(
    root,
    text="⭐ Eco Score: 0",
    font=("Arial", 16),
    bg="#e8f5e9"
)
score_label.pack(pady=10)

# Show a message about the user's progress
rank_label = tk.Label(
    root,
    text="🌱 Just getting started!",
    bg="#e8f5e9"
)
rank_label.pack()


# Check the item and find out which bin it belongs in
def check():
    global last_bin

    item = entry.get().strip()

    # Handle empty input
    if item == "":
        result.config(
            text="Please enter a waste item!",
            fg="red"
        )
        last_bin = None
        return

    last_bin = predict(item)

    # Handle unknown waste items
    if last_bin == "Unknown":
        result.config(
            text="Unknown waste item!",
            fg="orange"
        )
        last_bin = None
        return

    colors = {
        "Recycle": "green",
        "Compost": "brown",
        "Trash": "red"
    }

    result.config(
        text=f"Put it in the {last_bin.upper()} bin!",
        fg=colors[last_bin]
    )


# Add points to the user's eco score
def add_score():
    global score, last_bin

    if last_bin:
        score += points[last_bin]

        score_label.config(
            text=f"⭐ Eco Score: {score}"
        )

        if score >= 50:
            rank_label.config(
                text="🏆 You are an EcoGuardian Hero!"
            )

        elif score >= 20:
            rank_label.config(
                text="🌿 Nice! Keep going!"
            )

        # Prevent collecting points multiple times
        last_bin = None

        result.config(
            text="Points added successfully!",
            fg="green"
        )

    else:
        result.config(
            text="Check a valid waste item first!",
            fg="red"
        )


# Add a button to check the entered item
tk.Button(
    root,
    text="Check",
    command=check,
    bg="#66bb6a",
    font=("Arial", 12)
).pack(pady=5)

# Add another button to update the eco score
tk.Button(
    root,
    text="Add to my score",
    command=add_score,
    bg="#ffd54f",
    font=("Arial", 12)
).pack(pady=5)

# Keep the app open until the user closes it
root.mainloop()
# AI EcoGuardian – Smart Waste Sorting and Eco Score App

## About the Project

AI EcoGuardian is a Python desktop application designed to make waste sorting easier. It helps users figure out which bin an item belongs in: Recycle, Compost, or Trash.

The application uses a simple Naive Bayes classification algorithm to predict the correct category based on the words entered by the user.

It also includes an Eco Score system that rewards users with points for sorting different types of waste, making the experience more interactive and encouraging.

## Features

- **Waste Classification:** Enter the name of a waste item to find out where it belongs.
- **Three Waste Categories:** Identifies items as Recycle, Compost, or Trash.
- **Eco Score System:** Earn points based on the waste category.
- **Progress Tracking:** Displays encouraging messages as your score increases.
- **Simple Interface:** Easy-to-use desktop application built with Tkinter.
- **Unknown Item Detection:** Recognizes when an item cannot be classified.

## Technologies Used

- Python
- Tkinter for the graphical user interface
- Naive Bayes classification algorithm
- Math library
- Collections library

## How the Scoring System Works

Users earn points depending on the category of waste they enter.

| Waste Category | Points |
|---|---:|
| Recycle | 10 |
| Compost | 8 |
| Trash | 2 |

As users collect points, they receive progress messages:

- Below 20 points: Just getting started!
- 20–49 points: Nice! Keep going!
- 50 or more points: EcoGuardian Hero!

## How to Run the Project

1. Make sure Python is installed on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python AIEcoGuardian.py
```

6. Enter a waste item in the input field.
7. Click the **Check** button to see its category.
8. Click **Add to my score** to collect your points.

## Why I Made This Project

Proper waste sorting is a small but important step towards protecting the environment. I wanted to create something simple and useful that could help people understand how to separate everyday waste.

AI EcoGuardian combines basic machine learning concepts with an interactive scoring system to make waste sorting easier to understand and more engaging.

## Project Details

- **Project Name:** AI EcoGuardian
- **Language:** Python
- **Application Type:** Desktop Application
- **Main Algorithm:** Naive Bayes Classification

---

## Future Improvements

Some features that could be added in the future include:
- More waste item categories.
- A larger waste classification dataset.
- A more detailed eco score dashboard.
- Improved classification accuracy.


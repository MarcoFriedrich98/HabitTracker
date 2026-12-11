# Habit Tracking App

A command-line Habit Tracking application developed in Python. The application allows users to create, manage, complete, and analyse their habits. It uses object-oriented programming for habit management and functional programming for habit analytics.

## Features

- **Create Habits:** Create new habits with a name and a defined periodicity.
- **Manage Habits:** View and delete existing habits.
- **Complete Habits:** Mark habits as completed and automatically record completion timestamps.
- **Multiple Periodicities:** Support for the following tracking intervals:
  - Daily
  - Multiple times per day
  - Weekly
  - Multiple times per week
  - Monthly
  - Multiple times per month
- **Streak Tracking:** Automatically calculate current and longest habit streaks.
- **Habit Analytics:** Analyse tracked habits.
- **Data Storage:** Store habit data in a JSON file so that it remains available between application sessions.

## Project Structure

```text
habit_tracking_app/
│
├── main.py              # Main navigation and command-line interface
├── HabitManager.py     # Habit classes and habit management logic
├── habits.json          # Persistent habit data (created automatically)
├── HabitAnalytics.py         # Habit analytics using functional programming
└── test_habit.py        # Automated tests using pytest
```

## Requirements

- Python 3.7 or higher
- Click
- Pytest (for running tests)

## Installation

1. Clone the repository:

   ```bash
   git clone <https://github.com/MarcoFriedrich98/HabitTracker.git>
   ```

2. Navigate to the project directory:

   ```bash
   cd habit_tracking_app
   ```

3. Install the required packages:

   ```bash
   pip install click
   pip install pytest
   ```

## Usage

Start the application by running the main module in the terminal:

```bash
python main.py
```

The command-line interface provides the following main options:

- **Manage Habit:** Create, manage or delete habits.
- **Complete Habit:** Mark an existing habit as completed.
- **Analyse Habit:** View and execute habit analytics.
- **Exit:** Close the application.

Follow the instructions displayed in the command-line interface to navigate through the application.

## Data Storage

All habit data is stored in `habits.json`.

Each habit contains the following information:

- Habit name
- Periodicity
- Creation timestamp
- Completion timestamps
- Target completion count
- Current streak
- Longest streak

The JSON file is loaded when the application starts and will be updated whenever habit data changes.

## Running Tests

The project uses `pytest` for testing.

Run all tests from the created project directory:

```bash
pytest
```

To run the tests with more detailed output:

```bash
pytest -v
```

## Technical Implementation

The application combines two programming paradigms:

**Object-Oriented Programming (OOP)**

The `HabitManager.py` module contains the classes which are responsible for creating, managing, completing, and deleting habits.

**Functional Programming**

The `HabitAnalytics.py` module contains functions for analysing habit data. By executing this module no objects from `HabitManager.py` will be modified or changed.


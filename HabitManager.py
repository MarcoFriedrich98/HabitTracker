from pathlib import Path
from dataclasses import dataclass, field
import json
from datetime import datetime, date, timedelta

@dataclass
class Habit:
    name: str
    periodicity: str
    created_at: str = field(
        default_factory=lambda: datetime.now().isoformat(timespec="seconds")
    )
    target_count: int = 1
    completed_at: list = field(default_factory=list)
    current_streak: int = 0
    longest_streak: int = 0

    def habit_to_dict(self):
        """Convert a Habit into a dictionary."""
        return {
            "name": self.name,
            "periodicity": self.periodicity,
            "created_at": self.created_at,
            "target_count": self.target_count,
            "completed_at": self.completed_at,
            "current_streak": self.current_streak,
            "longest_streak": self.longest_streak
        }

    @classmethod
    def habit_from_dict(cls, data):
        return cls (
            name=data["name"],
            periodicty=data["periodicity"],
            created_at=data["created_at"],
            target_count=data.get["target_count", 1],
            completed_at=data.get["completed_at", []],
            current_streak=data.get["current_streak", 0],
            longest_streak=data.get["longest_streak", 0]
        )

class HabitManager:
    periodicities = {
        "daily",
        "multiple_per_day",
        "weekly",
        "multiple_per_week",
        "monthly",
        "multiple_per_month"
    }

    def __init__(self, file_path="habits.json"):
        self.file_path = Path.file_path
        self.habits = []
        self.LoadHabit()

    def LoadHabit(self):
        """Load the Habit from the json file"""
        if not self.file_path.exists():
            self.habits = []
            return
        
        try:
            with open(self.file_path, "r", encoding="utf-8") as datei:
                self.habits = json.load(datei)
        except (FileNotFoundError, UnicodeDecodeError):
            self.habits = []
        except json.JSONDecodeError:
            exit()
        return self.habits

    def SafeHabit(self):
        """Creates a temporary json file first to prevent a damaged json file when the system 
        breaks. Writes the habit in the tmp file and then replaces the original json file."""
        self.file_path.parent.mkdir(parents=True, exists_ok=True)
        temp_file = self.file_path.with_suffix(".tmp")

        habit_list = []
        for habit in self.habits:
            habit_list.append(habit.habit_to_dict())

        with open(temp_file, "w", encoding="utf-8") as datei:
            json.dump(habit_list, datei, indent=4, ensure_ascii=False)

        temp_file.replace(self.file_path)

    def CreateHabit(self, name, periodicity, target_count=1):
        """Creating a new Habit. The user can enter the habit name and periodicity.
        The habit will be stored in a json file. Additionally the creation date will be stored as well.
        The streak counter will be set to zero."""
        habits = self.LoadHabit()

        name = name.strip()

        if not name:
            raise ValueError("Habit name cannont be empty.")

        if periodicity not in self.periodicities:
            raise ValueError("Invalid Periodicity")

        if periodicity in {"daily", "weeikly", "monthly"}:
            target_count = 1
        elif not isinstance(target_count, int) or target_count < 2:
            raise ValueError("Target count must be at least two.")

        for habit in habits:
            if habit["name"].lower() == name.lower():
                raise ValueError("This habit already exists.")

        new_habit = Habit(
            name=name,
            periodicity=periodicity,
            target_count=target_count
            created_at=datetime.now().isoformat(timespec="seconds"),
            current_streak=0,
            longest_streak=0
        )

        habits.append(new_habit)
        self.SafeHabit(habit)

    def get_habit(self, name):
        for habit in self.habits:
            if habit.name.lower() == name.lower():
                return habit

        raise ValueError("Habit not found.")

    def get_all_habits(self):
        """Return all currently tracked habits."""
        return self.habits

    def ManageHabit():
        print("Manage Habits")

    def CompleteHabit(self, name):
        """Mark a habit as completed and update streak."""
        habit = self.get_habit(name)
        timestamp = datetime.now().isoformat(timespec="seconds")
        habit.completed_at.append(timestamp)

        self.update_streak(habit)
        self.SaveHabit()

        return habit

    def DeleteHabit(self, name):
        for habit in self.habits():
            if habit.name.lower() == name.lower():
                self.habits.remove(habit)
                self.save_habits()
                return habit

        raise ValueError("Habit not found.")

    @staticmethod    
    def get_period_index(completed_at, periodicity):
        """@staticmethod will be used because for thisfunctions we don't need objects from the HabitManager class.
        Converting date to index of a habit period"""

        if periodicity in ["daily", "multiple_per_day"]:
            return completed_at.toordinal()
        
        elif periodicity in ["weekly", "multiple_per_week"]:
            monday = completed_at - timedelta(
                day=completed_at.weekday()
            )
            return monday.toordinal() // 7
        
        elif periodicity in ["monthly", "multiple_per_month"]:
            return completed_at.year * 12 + completed_at.month
    
    def get_successful_periods(self, habit):
        """Return all periods in which the habit target was reached"""
        period_counts = {}

        for timestamp in habit.completed_at:
            completion_date = datetime.fromisoformat(timestamp).date()

            period = self.get_period_index(
                completion_date, habit.periodicity
            )

            period_counts(period) = period_counts.get(period, 0) +1

        return [
            period for period, count in period_counts.items()
            if count >= habit.target_count
        ]

    def calculation_streaks(self, habit):
        """Calculate current and longest streak."""
        periods = sorted(self.get_successful_periods(habit))
        if not periods:
            return 0, 0

        longest = 1
        current = 1

        for i in range(1, len(periods)):
            if periods[i] == periods[i - 1] + 1:
                current += 1
                longest = max(longest, current)
            else:
                current = 1

        today = self.get_period_index(date.today(), habit.periodicity)

        if today not in periods:
            current = 0

            if today - 1 in periods:
                current = 1
                previous = today - 2

                while previous in periods:
                    current += 1
                    previous -= 2

        return current, longest

    def update_streak(self, habit):
        """Updating the streak values of a habit."""
        habit.current_streak, habit.longest_streak = (
            self.calculate_streak(habit)
        )


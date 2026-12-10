import HabitManager

def show_all_habits(habits):
    """Return all currently tracked habits"""
    return list(habits)

def show_habits_with_same_periodicity(habits, periodicity):
    """Return habits with the matching periodicity"""
    return [
        habit for habit in habits
        if habit.periodicity == periodicity
    ]

def show_longest_streak(habits):
    """Show the longest streak of all currently tracked habits"""
    if not habits:
        return None

    return max(
        habits,
        key=lambda habit: habit.longest_streak
    )

def show_longest_streak_given_habit(habits, name):
    """Show the longest streak of the requested habit"""
    for habit in habits:
        if habit.name.lower() == name.lower():
            return habit.longest_streak

    return None

def show_current_habits(habits):
    """Show current streaks of all tracked habits"""
    return [
        {
            "name": habit.name,
            "current_streak": habit.current_streak
        }
        for habit in habits
    ]


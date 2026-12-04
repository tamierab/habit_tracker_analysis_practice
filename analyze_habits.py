"""Habit tracker analysis.

Reads habits.csv and answers one question:
does sleeping more go along with better study time and mood?
"""

import csv
from statistics import mean


def load_data(path):
    """Read the CSV file and return a list of rows (each row is a dictionary)."""
    rows = []
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            rows.append(
                {
                    "date": row["date"],
                    "sleep_hours": float(row["sleep_hours"]),
                    "study_minutes": int(row["study_minutes"]),
                    "exercised": row["exercised"] == "yes",
                    "mood": int(row["mood_1_to_5"]),
                }
            )
    return rows


def summarize(rows):
    """Print overall averages."""
    print(f"Days tracked: {len(rows)}")
    print(f"Average sleep: {mean(r['sleep_hours'] for r in rows):.1f} hours")
    print(f"Average study time: {mean(r['study_minutes'] for r in rows):.0f} minutes")
    print(f"Average mood: {mean(r['mood'] for r in rows):.1f} / 5")


def compare_sleep(rows, cutoff=7.0):
    """Compare days with plenty of sleep vs. little sleep."""
    well_rested = [r for r in rows if r["sleep_hours"] >= cutoff]
    tired = [r for r in rows if r["sleep_hours"] < cutoff]

    print(f"\nDays with {cutoff}+ hours of sleep ({len(well_rested)} days):")
    print(f"  Average study time: {mean(r['study_minutes'] for r in well_rested):.0f} min")
    print(f"  Average mood: {mean(r['mood'] for r in well_rested):.1f} / 5")

    print(f"Days with less than {cutoff} hours of sleep ({len(tired)} days):")
    print(f"  Average study time: {mean(r['study_minutes'] for r in tired):.0f} min")
    print(f"  Average mood: {mean(r['mood'] for r in tired):.1f} / 5")


def compare_exercise(rows):
    """Compare mood on exercise days vs. non-exercise days."""
    active = [r["mood"] for r in rows if r["exercised"]]
    inactive = [r["mood"] for r in rows if not r["exercised"]]
    print(f"\nAverage mood when exercised: {mean(active):.1f} / 5")
    print(f"Average mood when not exercised: {mean(inactive):.1f} / 5")


if __name__ == "__main__":
    data = load_data("habits.csv")
    summarize(data)
    compare_sleep(data)
    compare_exercise(data)

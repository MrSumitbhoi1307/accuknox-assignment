
"""
Scores Chart
Fetch student scores from an API, calculate the average,
and show the scores as a bar chart.
"""

import sys
import requests
import matplotlib.pyplot as plt

URL = "https://raw.githubusercontent.com/MrSumitbhoi1307/accuknox-assignment/refs/heads/main/assignment-1/scores.json"


def fetch_scores():

    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()

        data = response.json()

        return data

    except requests.RequestException as e:
        print("API failed:", e)
        return None

    except ValueError as e:
        print("Invalid JSON response:", e)
        return None


def calculate_average(students):

    if not students:
        return 0

    scores = [s["score"] for s in students]

    average = sum(scores) / len(scores)

    return average


def plot_scores(students, average):

    names = [s["name"] for s in students]
    scores = [s["score"] for s in students]

    plt.figure(figsize=(8, 5))

    plt.bar(names, scores, label="Student Scores")

    plt.axhline(
        y=average,
        linestyle="--",
        label=f"Average Score: {average:.2f}"
    )

    plt.title("Student Scores Chart")
    plt.xlabel("Student Names")
    plt.ylabel("Scores")

    plt.legend()

    plt.tight_layout()

    # Save chart inside assignment-1 folder
    plt.savefig("assignment-1/scores_chart.png")

    plt.show()


def main():

    students = fetch_scores()

    if students is None:
        print("Program stopped because API failed.")
        sys.exit(1)

    average = calculate_average(students)

    print("Total Students:", len(students))
    print("Average Score:", round(average, 2))

    plot_scores(students, average)


if __name__ == "__main__":
    main()

import csv
import json
import requests

CSV_FILE = "student.csv"
SAMPLE_FILE = "student_data.json"
OUTPUT_FILE = "result.json"
API_URL = "https://jsonplaceholder.typicode.com/users"
SUBJECTS = ["maths", "python", "ai"]


def read_students(filename):
    """Read the CSV file into a list of dictionaries."""
    with open(filename, newline="") as file:
        return list(csv.DictReader(file))


def get_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    return "F"


def fetch_extra_data():
    """Get data from REST API or sample JSON file."""
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()

        print("Data source: REST API")
        return response.json()

    except (requests.RequestException, ValueError):
        print("Data source: sample JSON file (API not reachable)")

        with open(SAMPLE_FILE) as file:
            return json.load(file)


def combine(students, extra_data):
    """Calculate marks and combine student information."""

    lookup = {item["id"]: item for item in extra_data}
    results = []

    for student in students:

        marks = {
            subject: int(student[subject])
            for subject in SUBJECTS
        }

        total = sum(marks.values())

        percentage = round(total / len(SUBJECTS), 2)

        extra = lookup.get(int(student["id"]), {})

        results.append({
            "id": int(student["id"]),
            "name": student["name"],
            "marks": marks,
            "total": total,
            "percentage": percentage,
            "grade": get_grade(percentage),
            "email": extra.get("email", "N/A"),
            "city": extra.get("address", {}).get("city", "N/A")
        })

    return results


def main():

    students = read_students(CSV_FILE)

    results = combine(students, fetch_extra_data())

    with open(OUTPUT_FILE, "w") as file:
        json.dump(results, file, indent=4)

    print(f"\n{'ID':<4}{'Name':<9}{'Total':<7}{'Percent':<9}{'Grade':<7}{'City'}")

    print("-" * 48)

    for r in results:
        print(
            f"{r['id']:<4}"
            f"{r['name']:<9}"
            f"{r['total']:<7}"
            f"{r['percentage']:<9}"
            f"{r['grade']:<7}"
            f"{r['city']}"
        )

    print(f"\nCombined data saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
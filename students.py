students = {
    "Alice": 85, "Bob": 92, "Charlie": 78, "David": 90}

def max_score():
    max_score = max(students.values())
    for student, score in students.items():
        if score == max_score:
            return f"{student} has the highest score of {score}."

def min_score():
    min_score = min(students.values())
    for student, score in students.items():
        if score == min_score:
            return f"{student} has the lowest score of {score}."

if __name__ == "__main__":
    print(max_score())
    print(min_score())
    print({student: score for student, score in students.items() if score > 80})
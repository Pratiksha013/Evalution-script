
import os
import sys

def evaluate_application(source_dir):

    checks = {
        "Application file exists": os.path.isfile(
            os.path.join(source_dir, "app.py")
        ),

        "Requirements file exists": os.path.isfile(
            os.path.join(source_dir, "requirements.txt")
        ),

        "README file exists": os.path.isfile(
            os.path.join(source_dir, "README.md")
        ),

        "Tests directory exists": os.path.isdir(
            os.path.join(source_dir, "tests")
        ),

        "Test file exists": os.path.isfile(
            os.path.join(source_dir, "tests", "test_app.py")
        )
    }

    total = len(checks)
    passed = sum(checks.values())

    score = int((passed / total) * 100)

    report = [
        "APPLICATION EVALUATION REPORT",
        "============================="
    ]

    for name, result in checks.items():
        status = "PASS" if result else "FAIL"
        report.append(f"{name}: {status}")

    report.append("=============================")
    report.append(f"Final Score: {score}/100")

    report_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "evaluation-report.txt"
    )

    with open(report_path, "w") as file:
        file.write("\n".join(report))

    score_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "score.txt"
    )

    with open(score_path, "w") as file:
        file.write(str(score))

    print("\n".join(report))

    if score >= 70:
        print("RESULT: PASS")
    else:
        print("RESULT: FAIL")

    return score


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage: python evaluate.py <source_directory>")
        sys.exit(2)

    score = evaluate_application(sys.argv[1])

    if score < 70:
        sys.exit(1)

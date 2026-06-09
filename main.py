import datetime
import os

# ── File names ──────────────────────────────────────────────
REPORTS_FILE     = "reports.txt"
REVIEWS_FILE     = "reviews.txt"
IMPROVEMENTS_FILE = "improvements.txt"

HOMEWORK_TARGET  = 3   # minimum goals expected


# ════════════════════════════════════════════════════════════
#  HELPER FUNCTIONS
# ════════════════════════════════════════════════════════════

def get_timestamp():
    """Return current date-time as a readable string."""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def count_lines(filename):
    """Return the number of non-empty lines in a file."""
    if not os.path.exists(filename):
        return 0
    with open(filename, "r") as f:
        return sum(1 for line in f if line.strip())


def read_lines(filename):
    """Return all non-empty lines from a file as a list."""
    if not os.path.exists(filename):
        return []
    with open(filename, "r") as f:
        return [line.strip() for line in f if line.strip()]


def append_line(filename, line):
    """Append one line to a file."""
    with open(filename, "a") as f:
        f.write(line + "\n")


def progress_bar(current, target, width=20):
    """Draw a simple text progress bar."""
    filled = int(width * min(current, target) / target)
    bar    = "█" * filled + "░" * (width - filled)
    return f"[{bar}] {current}/{target}"


def divider(char="─", width=60):
    print(char * width)


# ════════════════════════════════════════════════════════════
#  F1 — SUBMIT REPORT
# ════════════════════════════════════════════════════════════

def submit_report():
    divider("═")
    print("        📄  SUBMIT YOUR REPORT")
    divider("═")

    report_number = count_lines(REPORTS_FILE) + 1

    name    = input("  Your Name          : ").strip()
    scope   = input("  Target Scope       : ").strip()
    tools   = input("  Tools Used         : ").strip()
    finding = input("  Key Finding        : ").strip()
    impact  = input("  Impact Summary     : ").strip()

    if not all([name, scope, tools, finding, impact]):
        print("\n  ⚠️  All fields are required. Report NOT saved.\n")
        return

    timestamp = get_timestamp()
    line = (
        f"[REPORT #{report_number}] | {timestamp} | "
        f"Student: {name} | Scope: {scope} | "
        f"Tools: {tools} | Finding: {finding} | "
        f"Impact: {impact}"
    )
    append_line(REPORTS_FILE, line)

    print(f"\n  ✅  Report #{report_number} saved successfully!\n")


# ════════════════════════════════════════════════════════════
#  F2 — VIEW ALL REPORTS
# ════════════════════════════════════════════════════════════

def view_reports():
    divider("═")
    print("        📋  ALL SUBMITTED REPORTS")
    divider("═")

    lines = read_lines(REPORTS_FILE)
    if not lines:
        print("  No reports found yet.\n")
        return

    for line in lines:
        parts = line.split(" | ")
        print()
        for part in parts:
            print(f"    {part}")
        divider()
    print()


# ════════════════════════════════════════════════════════════
#  F3 — ADD PEER REVIEW
# ════════════════════════════════════════════════════════════

def add_review():
    divider("═")
    print("        🔍  ADD PEER REVIEW")
    divider("═")

    total_reports = count_lines(REPORTS_FILE)
    if total_reports == 0:
        print("  No reports available to review yet.\n")
        return

    print(f"  Available reports: #1 to #{total_reports}")
    try:
        report_num = int(input("  Enter report number to review: "))
        if report_num < 1 or report_num > total_reports:
            print("  ⚠️  Invalid report number.\n")
            return
    except ValueError:
        print("  ⚠️  Please enter a valid number.\n")
        return

    reviewer   = input("  Your Name                    : ").strip()
    well_done  = input("  What was done well           : ").strip()
    improve    = input("  What needs improvement       : ").strip()

    while True:
        try:
            score = int(input("  Score (1–10)                 : "))
            if 1 <= score <= 10:
                break
            else:
                print("  ⚠️  Score must be between 1 and 10.")
        except ValueError:
            print("  ⚠️  Please enter a number.")

    if not all([reviewer, well_done, improve]):
        print("\n  ⚠️  All fields are required. Review NOT saved.\n")
        return

    timestamp = get_timestamp()
    line = (
        f"[REVIEW] | {timestamp} | For Report #{report_num} | "
        f"Reviewer: {reviewer} | Well done: {well_done} | "
        f"Improve: {improve} | Score: {score}/10"
    )
    append_line(REVIEWS_FILE, line)

    print(f"\n  ✅  Review for Report #{report_num} saved!\n")


# ════════════════════════════════════════════════════════════
#  F4 — VIEW ALL REVIEWS
# ════════════════════════════════════════════════════════════

def view_reviews():
    divider("═")
    print("        🗂️  ALL PEER REVIEWS")
    divider("═")

    lines = read_lines(REVIEWS_FILE)
    if not lines:
        print("  No reviews found yet.\n")
        return

    for line in lines:
        parts = line.split(" | ")
        print()
        for part in parts:
            print(f"    {part}")
        divider()
    print()


# ════════════════════════════════════════════════════════════
#  F5 — ADD IMPROVEMENT GOAL
# ════════════════════════════════════════════════════════════

def add_improvement():
    divider("═")
    print("        🎯  ADD IMPROVEMENT GOAL")
    divider("═")

    current = count_lines(IMPROVEMENTS_FILE)
    print(f"  Goals logged so far : {current}")
    print(f"  Homework target     : {HOMEWORK_TARGET} goals minimum\n")

    name = input("  Your Name    : ").strip()
    goal = input("  Your Goal    : ").strip()

    if not name or not goal:
        print("\n  ⚠️  Name and goal are required.\n")
        return

    timestamp = get_timestamp()
    line = f"[GOAL #{current + 1}] | {timestamp} | Student: {name} | Goal: {goal}"
    append_line(IMPROVEMENTS_FILE, line)

    new_count = current + 1
    print(f"\n  ✅  Goal #{new_count} saved!")

    if new_count >= HOMEWORK_TARGET:
        print(f"  🏆  Homework target met! ({new_count}/{HOMEWORK_TARGET} goals)\n")
    else:
        remaining = HOMEWORK_TARGET - new_count
        print(f"  📌  {remaining} more goal(s) needed to meet homework target.\n")


# ════════════════════════════════════════════════════════════
#  F6 — VIEW IMPROVEMENT GOALS
# ════════════════════════════════════════════════════════════

def view_improvements():
    divider("═")
    print("        📌  IMPROVEMENT GOALS")
    divider("═")

    lines = read_lines(IMPROVEMENTS_FILE)
    if not lines:
        print("  No goals logged yet.\n")
        return

    for line in lines:
        parts = line.split(" | ")
        print()
        for part in parts:
            print(f"    {part}")
        divider()

    count = len(lines)
    if count < HOMEWORK_TARGET:
        print(f"\n  ⚠️  Reminder: Log at least {HOMEWORK_TARGET} goals for homework.")
        print(f"     You have {count}. Need {HOMEWORK_TARGET - count} more.\n")
    else:
        print(f"\n  ✅  Great work! Homework target met ({count}/{HOMEWORK_TARGET}).\n")


# ════════════════════════════════════════════════════════════
#  F7 — CLASS DASHBOARD
# ════════════════════════════════════════════════════════════

def class_dashboard():
    divider("═")
    print("        📊  CLASS DASHBOARD")
    divider("═")

    total_reports  = count_lines(REPORTS_FILE)
    total_reviews  = count_lines(REVIEWS_FILE)
    total_goals    = count_lines(IMPROVEMENTS_FILE)

    print(f"\n  📄  Reports submitted  : {total_reports}")
    print(f"  🔍  Peer reviews added : {total_reviews}")
    print(f"  🎯  Improvement goals  : {total_goals}")

    print(f"\n  Homework Goal Progress ({HOMEWORK_TARGET} goals target):")
    print(f"  {progress_bar(total_goals, HOMEWORK_TARGET)}")

    print("\n  📚  OWASP Reference:")
    print("  https://owasp.org/www-community/Vulnerability_Disclosure")
    print()
    divider("═")
    print()


# ════════════════════════════════════════════════════════════
#  MAIN MENU
# ════════════════════════════════════════════════════════════

def show_menu():
    divider("═")
    print("   🛡️   DAY 13 — SUBMISSION & REVIEW SYSTEM")
    divider("═")
    print("   1. Submit Report")
    print("   2. View All Reports")
    print("   3. Add Peer Review")
    print("   4. View All Reviews")
    print("   5. Add Improvement Goal")
    print("   6. View Improvement Goals")
    print("   7. Class Dashboard")
    print("   8. Exit")
    divider()


def main():
    print("\n  Welcome to the Cybersecurity Training — Day 13 System!\n")

    while True:
        show_menu()
        choice = input("  Enter your choice (1-8): ").strip()

        if choice == "1":
            submit_report()
        elif choice == "2":
            view_reports()
        elif choice == "3":
            add_review()
        elif choice == "4":
            view_reviews()
        elif choice == "5":
            add_improvement()
        elif choice == "6":
            view_improvements()
        elif choice == "7":
            class_dashboard()
        elif choice == "8":
            print("\n  👋  Goodbye! Keep learning and stay secure.\n")
            break
        else:
            print("\n  ⚠️  Invalid choice. Please enter a number from 1 to 8.\n")


# ════════════════════════════════════════════════════════════
if __name__ == "__main__":
    main()

issues = []  # each issue is a dictionary


def show_menu():
    print("\n--- Campus Issue Tracker ---")
    print("1. Report a new issue")
    print("2. View all issues")
    print("3. Mark an issue as resolved")
    print("4. Summary report")
    print("5. Exit")


def add_issue():
    category = input("Category (Facilities/Tech/Crowding/Info): ").strip()
    location = input("Location: ").strip()
    description = input("Describe the problem: ").strip()
    severity = input("Severity (Low/Medium/High): ").strip().capitalize()

    if severity not in ("Low", "Medium", "High"):
        severity = "Medium"

    issue = {
        "id": len(issues) + 1,
        "category": category if category else "General",
        "location": location if location else "Unspecified",
        "description": description if description else "No description provided",
        "severity": severity,
        "status": "Open",
    }
    issues.append(issue)
    print(f"Issue #{issue['id']} saved!")


def view_issues():
    if len(issues) == 0:
        print("No issues yet.")
        return

    print("\n--- All Reported Campus Issues ---")
    for issue in issues:
        print(
            f"[{issue['id']}] {issue['category']} | {issue['location']} | "
            f"Severity: {issue['severity']} | Status: {issue['status']}"
        )
        print(f"    Details: {issue['description']}")


def resolve_issue():
    if len(issues) == 0:
        print("No issues available to resolve.")
        return

    view_issues()
    try:
        target_id = int(input("\nEnter the Issue ID to mark as resolved: "))
    except ValueError:
        print("Please enter a valid numeric ID.")
        return

    for issue in issues:
        if issue["id"] == target_id:
            if issue["status"] == "Resolved":
                print(f"Issue #{target_id} is already marked as Resolved.")
            else:
                issue["status"] = "Resolved"
                print(f"Issue #{target_id} marked as Resolved!")
            return

    print(f"No issue found with ID #{target_id}.")


def summary_report():
    total = len(issues)
    if total == 0:
        print("No data available for a summary report.")
        return

    open_count = sum(1 for i in issues if i["status"] == "Open")
    resolved_count = sum(1 for i in issues if i["status"] == "Resolved")
    high_severity_open = sum(
        1 for i in issues if i["severity"] == "High" and i["status"] == "Open"
    )

    category_counts = {}
    for i in issues:
        cat = i["category"]
        category_counts[cat] = category_counts.get(cat, 0) + 1

    print("\n--- Campus Issues Summary Report ---")
    print(f"Total Issues Logged : {total}")
    print(f"Open Issues         : {open_count}")
    print(f"Resolved Issues     : {resolved_count}")
    print(f"High-Severity Open  : {high_severity_open}")
    print("By Category:")
    for cat, count in category_counts.items():
        print(f"  - {cat}: {count}")


while True:
    show_menu()
    choice = input("Enter choice: ").strip()

    if choice == "1":
        add_issue()
    elif choice == "2":
        view_issues()
    elif choice == "3":
        resolve_issue()
    elif choice == "4":
        summary_report()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number from 1 to 5.")
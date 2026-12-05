"""Rule-based computer troubleshooting assistant. No machine learning or external packages."""

ISSUES = {
    "1": "No internet connection",
    "2": "Computer running slowly",
    "3": "Python command not found",
    "4": "Application will not open",
}


def recommend(issue: str, answer: str) -> tuple[str, str]:
    """Return the fired rule identifier and its safe, predefined recommendation."""
    answer = answer.strip().lower()
    # Apply specific condition rules before the fallback, and reject unknown answers.
    if answer not in {"yes", "no"}:
        return "VALIDATION", "Please answer yes or no."
    if issue == "1":
        if answer == "no":
            return "NET-1", "Connect to Wi-Fi or Ethernet, then retry the connection."
        elif answer == "yes":
            return "NET-2", "Check whether another website loads; if not, restart your router when safe."
    elif issue == "2":
        if answer == "yes":
            return "PERF-1", "Close unnecessary applications and check Task Manager for heavy resource use."
        elif answer == "no":
            return "PERF-2", "Check free disk space and restart the computer after saving your work."
    elif issue == "3":
        if answer == "yes":
            return "PY-1", "Use python3 --version inside Ubuntu; verify the terminal is connected to WSL."
        elif answer == "no":
            return "PY-2", "Install Python from the official source or use the installed Ubuntu interpreter."
    elif issue == "4":
        if answer == "yes":
            return "APP-1", "Review the error message and confirm the application version and dependencies."
        elif answer == "no":
            return "APP-2", "Try opening the application from its installed location, then check Task Manager."
    return "UNKNOWN", "Choose a valid issue number from 1 to 4."


def follow_up(issue: str) -> str:
    """Map each issue to one yes/no diagnostic question."""
    if issue == "1":
        return "Is your device connected to Wi-Fi or Ethernet?"
    elif issue == "2":
        return "Are many applications open at the same time?"
    elif issue == "3":
        return "Are you running Python inside Ubuntu/WSL?"
    elif issue == "4":
        return "Does an error message appear?"
    return ""


def main() -> None:
    """Interactive terminal interface with input validation and an exit option."""
    print("RULE-BASED COMPUTER DIAGNOSTIC ASSISTANT")
    print("Educational guidance only; no system changes are made.\n")
    while True:
        print("\n".join(f"{key}. {value}" for key, value in ISSUES.items()))
        print("0. Exit")
        issue = input("Choose an issue (0-4): ").strip()
        if issue == "0":
            print("Goodbye!")
            return
        if issue not in ISSUES:
            print("Please choose a number from 0 to 4.")
            continue
        print(follow_up(issue))
        answer = input("Answer yes or no: ").strip()
        rule, advice = recommend(issue, answer)
        print(f"[{rule}] {advice}")
        if rule == "VALIDATION":
            continue


if __name__ == "__main__":
    main()

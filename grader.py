def grade(task, output):
    if output.strip() == task["expected"]:
        return 1.0
    return 0.0

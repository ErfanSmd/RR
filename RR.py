# round_robin_v2.py
# Round Robin Algorithm - Refactored Version
# Structure: helper functions + main logic


# ---------- INPUT ----------
def get_tasks():
    """Read tasks from the user"""
    n = int(input("Number of tasks: "))
    tasks = []
    for i in range(n):
        print(f"\nTask {i + 1}:")
        tasks.append({
            "name": input("Name: "),
            "arrival": int(input("Arrival time: ")),
            "burst": int(input("Burst time: ")),
            "remaining": 0,   # will be set below
            "start": None
        })
        tasks[-1]["remaining"] = tasks[-1]["burst"]
    return tasks


# ---------- SCHEDULER ----------
def round_robin(tasks, quantum):
    """Run Round Robin and return (finished_tasks, gantt)"""
    tasks = sorted(tasks, key=lambda t: t["arrival"])

    time = 0
    queue = []
    gantt = []
    finished = []
    i = 0   # index for the sorted tasks list

    # Add tasks that arrived at time 0
    while i < len(tasks) and tasks[i]["arrival"] <= time:
        queue.append(tasks[i])
        i += 1

    while queue or i < len(tasks):
        # No task ready → jump to next arrival
        if not queue:
            next_time = tasks[i]["arrival"]
            gantt.append(("IDLE", time, next_time))
            time = next_time
            while i < len(tasks) and tasks[i]["arrival"] <= time:
                queue.append(tasks[i])
                i += 1
            continue

        # Pick the first task in the queue
        current = queue.pop(0)

        if current["start"] is None:
            current["start"] = time

        # Run for one quantum (or less if it finishes)
        run_time = min(quantum, current["remaining"])
        start = time
        time += run_time
        current["remaining"] -= run_time
        gantt.append((current["name"], start, time))

        # Add any new tasks that arrived during this run
        while i < len(tasks) and tasks[i]["arrival"] <= time:
            queue.append(tasks[i])
            i += 1

        # Task finished?
        if current["remaining"] == 0:
            finished.append({
                "name": current["name"],
                "arrival": current["arrival"],
                "burst": current["burst"],
                "start": current["start"],
                "finish": time,
                "waiting": time - current["arrival"] - current["burst"],
                "turnaround": time - current["arrival"]
            })
        else:
            # Not done → back of the queue
            queue.append(current)

    finished.sort(key=lambda t: t["name"])
    return finished, gantt


# ---------- OUTPUT ----------
def print_results(finished, gantt, quantum):
    """Print the table, averages, and Gantt chart"""
    print("\n" + "=" * 62)
    print(f"Round Robin Result  (Quantum = {quantum})")
    print("=" * 62)

    header = (f"{'Name':<8}{'Arrival':<10}{'Burst':<8}{'Start':<8}"
              f"{'Finish':<8}{'Waiting':<10}{'Turnaround':<10}")
    print(header)
    print("-" * 62)

    total_wait = 0
    total_turn = 0
    for t in finished:
        print(f"{t['name']:<8}{t['arrival']:<10}{t['burst']:<8}"
              f"{t['start']:<8}{t['finish']:<8}"
              f"{t['waiting']:<10}{t['turnaround']:<10}")
        total_wait += t["waiting"]
        total_turn += t["turnaround"]

    n = len(finished)
    print("-" * 62)
    print(f"Average Waiting Time:    {total_wait / n:.2f}")
    print(f"Average Turnaround Time: {total_turn / n:.2f}")

    print("\nGantt Chart:")
    line = "|"
    times = "0"
    for name, s, f in gantt:
        line += f" {name} |"
        times += f"{f:>6}"
    print(line)
    print(times)


# ---------- MAIN ----------
def main():
    tasks = get_tasks()
    quantum = int(input("\nTime quantum: "))
    finished, gantt = round_robin(tasks, quantum)
    print_results(finished, gantt, quantum)


if __name__ == "__main__":
    main()
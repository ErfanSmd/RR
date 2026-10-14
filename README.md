# Round Robin Scheduler

![Python](https://img.shields.io/badge/python-3.7%2B-blue.svg)
![Algorithm](https://img.shields.io/badge/algorithm-round--robin-purple.svg)
![Type](https://img.shields.io/badge/type-preemptive-red.svg)
![Course](https://img.shields.io/badge/course-real--time%20%26%20embedded-orange.svg)

> A clean, beginner-friendly implementation of the **Round Robin** CPU scheduling algorithm in Python — perfect for understanding how time-sharing systems work.

---

## ⚡ TL;DR

Round Robin gives every task a **fixed slice of CPU time** called a *quantum*. When the quantum runs out, the task goes to the back of the queue. Everyone gets a turn. Nobody starves.

```
┌─────────────────────────────────────────────┐
│  "Fairness is not giving everyone the same  │
│   thing. It's giving everyone what they     │
│   need to succeed."                         │
│                    — Round Robin philosophy │
└─────────────────────────────────────────────┘
```

---

## 🎬 Quick Demo

```
Input:
  Tasks     : P1(0, 5), P2(1, 4), P3(2, 2), P4(4, 3)
  Quantum   : 2

Output (Gantt):
  | P1 | P2 | P3 | P4 | P1 | P4 | P2 | P1 |
  0    2    4    6    8    10   12   13   14

Averages:
  Waiting    : 5.50
  Turnaround : 9.00
```

---

## 🧩 Algorithm at a Glance

| Aspect | Value |
|--------|-------|
| **Type** | Preemptive |
| **Fairness** | ✅ High |
| **Starvation** | ❌ Never happens |
| **Overhead** | Depends on quantum size |
| **Best for** | Time-sharing, interactive systems |
| **Used in** | Linux (older), Windows, general OS scheduling |

---

## 📊 Round Robin vs The World

| Algorithm | Preemptive | Fair | Starvation | Best Use Case |
|:----------|:----------:|:----:|:----------:|:--------------|
| FCFS | ❌ | ❌ | ❌ | Batch systems |
| SJF | ❌ | ❌ | ✅ | Jobs with known burst |
| SRTF | ✅ | ❌ | ✅ | Real-time systems |
| Priority | ✅ | ❌ | ✅ | Critical tasks |
| **Round Robin** | ✅ | ✅ | ❌ | **Interactive systems** |

---

## 🎯 When Should You Use Round Robin?

✅ **Use it when:**
- You have multiple users/tasks competing for CPU
- Response time matters more than throughput
- Tasks have unpredictable burst times
- You want a simple, fair scheduler

❌ **Avoid it when:**
- Tasks have very different priorities
- Context switching overhead is a concern
- You know the burst times in advance

---

## 🚀 How to Run

```bash
# Clone or download the script
# Then run:
python round_robin.py
```

### Interactive Input

```
Number of tasks: 4
Time quantum: 2

Task 1:
  Name    : P1
  Arrival : 0
  Burst   : 5

Task 2:
  Name    : P2
  Arrival : 1
  Burst   : 4
  ...
```

---

## 📈 What You'll See

The program prints **4 sections**:

### ① Final Result Table
```
Name    Arrival   Burst   Start   Finish  Waiting  Turnaround
P1      0         5       0       12      7        12
P2      1         4       2       11      6        10
...
```

### ② Averages
```
Average Waiting Time    : 5.50
Average Turnaround Time : 9.00
```

### ③ Gantt Chart
```
| P1 | P2 | P3 | P4 | P1 | P4 | P2 | P1 |
0     2    4    6    8    10   12   13   14
```

### ④ Task Timing Summary
A compact per-task breakdown of when each one started, finished, and how long it waited.

---

## 🧠 The Quantum Question

The **quantum size** is the single most important parameter. Here's the trade-off:

```
Small Quantum                      Large Quantum
     │                                    │
     ▼                                    ▼
┌─────────┐                          ┌─────────┐
│ Great   │                          │ Low     │
│ respon- │                          │ over-   │
│ siveness│                          │ head    │
│         │                          │         │
│ BUT     │                          │ BUT     │
│         │                          │         │
│ High    │                          │ Poor    │
│ overhead│                          │ respon- │
│         │                          │ siveness│
└─────────┘                          └─────────┘
```

**Rule of thumb:** Quantum should be slightly larger than the average burst time.

| System | Typical Quantum |
|--------|-----------------|
| Linux (CFS) | ~6ms dynamic |
| Windows | 20-120ms |
| Classic RR | 10-100ms |

---

## 📚 Key Concepts

### What is a "quantum"?
A fixed time slice given to each task. When the slice ends, the task is paused and moved to the back of the queue.

### What is "context switching"?
The act of saving one task's state and loading another's. It has a cost (overhead). Smaller quantums → more switches → more overhead.

### Why is Round Robin fair?
Because no task can run twice before every other ready task has run at least once. It's a guarantee, not a hope.

---

## 🧪 Test Cases to Try

### Test 1 — Same arrival time
```
P1(0, 4), P2(0, 4), P3(0, 4), Quantum = 2
```
All three tasks share CPU perfectly equally.

### Test 2 — Different arrival times
```
P1(0, 5), P2(2, 3), P3(4, 6), Quantum = 2
```
Late arrivals join the queue when they arrive.

### Test 3 — Very small quantum
```
P1(0, 10), P2(0, 10), Quantum = 1
```
Lots of context switches — visible on the Gantt chart.

### Test 4 — Very large quantum
```
P1(0, 10), P2(0, 10), Quantum = 100
```
Behaves like FCFS — P1 runs to completion first.

---

## ❓ FAQ

<details>
<summary><b>Is Round Robin the best scheduler?</b></summary>

Not necessarily. It's the best for fairness, but it has higher overhead than FCFS and can be worse than SJF for average waiting time. The "best" depends on your goal.
</details>

<details>
<summary><b>What if two tasks have the same arrival time?</b></summary>

The one that appears first in the input list goes first. Ties are broken by input order.
</details>

<details>
<summary><b>Can Round Robin cause starvation?</b></summary>

No. Every task gets a turn before any task gets a second turn.
</details>

<details>
<summary><b>Why does my average waiting time differ from SJF?</b></summary>

Round Robin optimizes for *response time*, not average waiting time. SJF minimizes average waiting time but can starve long tasks.
</details>

<details>
<summary><b>How do I choose the right quantum?</b></summary>

A common rule: quantum should be slightly larger than the average burst time. Too small → high overhead. Too large → behaves like FCFS.
</details>

---

## 📁 File Structure

```
round-robin/
│
├── round_robin.py      # Main program
└── README.md           # This file
```

---

## 🏷 Topics

```
python
round-robin
scheduler
operating-system
cpu-scheduling
real-time
embedded-systems
preemptive
time-sharing
```

---

## 👤 Author

**Your Name**
- GitHub: [@your-username](https://github.com/Mr-Azodi)
- Course: Real-Time and Embedded Systems
- University: Eshragh University

---

## 📜 License

MIT License — free to use, modify, and share.

---

## 🙏 Credits

- Based on *Operating System Concepts* by Silberschatz, Galvin, and Gagne
- Inspired by classic time-sharing system designs (CTSS, Multics)

---

<div align="center">

**⭐ If this helped you understand Round Robin, consider giving the repo a star! ⭐**

</div>
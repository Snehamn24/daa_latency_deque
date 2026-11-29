# Real-Time Server CPU & API Latency Spike Tracker

A multi-language implementation and performance benchmark of the **Sliding-Window Maximum** algorithm using a **Monotonic Decreasing Deque**, implemented in **C**, **Java**, and **Python**.

## Overview

Modern cloud services and API gateways generate continuous streams of telemetry readings (such as request latency in milliseconds or CPU utilization percentages). Tracking the maximum reading over the most recent $k$ observations allows monitoring systems to detect spikes and trigger alerts or auto-scaling in real time.

Instead of scanning all $k$ elements for every window in $\Theta(n \cdot k)$ time, this project maintains candidate array indices in a **monotonic decreasing deque**, reducing the total time complexity to **$\Theta(n)$** (amortized $O(1)$ per reading) and auxiliary deque space to **$\Theta(k)$**.

## Repository Structure

```text
daa_latency_deque/
├── src/
│   ├── latency_deque.c      # C implementation using a flat index buffer
│   ├── LatencyDeque.java    # Java implementation using ArrayDeque<Integer>
│   └── latency_deque.py     # Python implementation using collections.deque
├── data/                    # Input datasets (n, k, and n telemetry readings)
├── run_all.py               # Automated runner to compile and benchmark all 3 languages
└── README.md
```

## How the Algorithm Works

For an input array `arr[0..n-1]` and window size `k` ($1 \le k \le n$), the deque stores **array indices** whose values remain in strictly decreasing order from front to back:

1. **Evict Expired Front Index:** While the deque is non-empty and `dq.front() <= i - k`, pop from the front (the index has slid out of window `[i - k + 1, i]`).
2. **Prune Dominated Back Indices:** While the deque is non-empty and `arr[dq.back()] <= arr[i]`, pop from the back (older, smaller/equal readings can never be a future window maximum).
3. **Push Current Index:** Push `i` to the back of the deque.
4. **Record Window Maximum:** Once `i >= k - 1`, record `arr[dq.front()]` as the peak for the current window.

## Complexity Analysis

| Metric | Complexity | Explanation |
| :--- | :--- | :--- |
| **Best-Case Time** | $\Theta(n)$ | Strictly decreasing inputs perform 0 back-pops; each index is pushed once and evicted from the front once. |
| **Average-Case Time** | $\Theta(n)$ | Amortized $O(1)$ per step; each index enters and leaves the deque at most once. |
| **Worst-Case Time** | $\Theta(n)$ | Strictly increasing inputs trigger at most $n - 1$ total back-pops across the entire pass. |
| **Auxiliary Space** | $\Theta(k)$ | At most $k$ active indices reside in the deque simultaneously (`n - k + 1` elements for the output array). |

## Prerequisites

* **C Compiler:** `gcc` (with `-O2` optimization)
* **Java:** JDK 11+ (`javac` and `java`)
* **Python:** Python 3.8+

## Compilation & Execution Commands

### Option 1: Automated Runner (Compiles & Runs All 3 Languages)

**Windows (Command Prompt):**
```cmd
py run_all.py
```

**Linux / macOS:**
```bash
python3 run_all.py
```

### Option 2: Compile and Run Individually

#### C (`gcc -O2`)

**Windows:**
```cmd
gcc -Wall -Wextra -O2 src\latency_deque.c -o src\latency_deque.exe
src\latency_deque.exe < data\input_6.txt
```

**Linux / macOS:**
```bash
gcc -Wall -Wextra -O2 src/latency_deque.c -o src/latency_deque
./src/latency_deque < data/input_6.txt
```

#### Java (`javac` / `java`)

**Windows:**
```cmd
javac src\LatencyDeque.java
java -cp src LatencyDeque < data\input_6.txt
```

**Linux / macOS:**
```bash
javac src/LatencyDeque.java
java -cp src LatencyDeque < data/input_6.txt
```

#### Python

**Windows:**
```cmd
py src\latency_deque.py < data\input_6.txt
```

**Linux / macOS:**
```bash
python3 src/latency_deque.py < data/input_6.txt
```

## Benchmarking Across Large Input Sizes

Each implementation runs a warm-up pass followed by `REPEAT` timed iterations (`REPEAT = 10000` for small inputs like `n = 6`, and `REPEAT = 10` for large inputs `n = 10,000` to `1,000,000`).

### 1. Generate Large Input Files (`n = 10^4, 10^5, 10^6`, `k = 100`)

```cmd
py -c "import random; [open(f'data\\input_{n}.txt','w').write(f'{n} 100\n' + ' '.join(str(random.randint(10, 500)) for _ in range(n)) + '\n') for n in (10000, 100000, 1000000)]"
```

### 2. Run Multi-Scale Benchmarks (Filtering Timing Output)

**Windows:**
```cmd
src\latency_deque.exe < data\input_1000000.txt | findstr "Execution"
java -cp src LatencyDeque < data\input_1000000.txt | findstr "Execution"
py src\latency_deque.py < data\input_1000000.txt | findstr "Execution"
```

**Linux / macOS:**
```bash
./src/latency_deque < data/input_1000000.txt | grep "Execution"
java -cp src LatencyDeque < data/input_1000000.txt | grep "Execution"
python3 src/latency_deque.py < data/input_1000000.txt | grep "Execution"
```

## Sample Execution Results (`n = 6, k = 3`, `10,000` Runs)

### Summary Comparison

| Language | Deque Implementation | Total Time (10,000 runs) | Avg Time / Run | Verified Output |
| :--- | :--- | :--- | :--- | :--- |
| **C (`gcc -O2`)** | Flat `int*` buffer (`front`/`back`) | `1.0000 ms` | `0.000100 ms` | `140 140 110 160` |
| **Java (JVM)** | `java.util.ArrayDeque<Integer>` | `7.9593 ms` | `0.000796 ms` | `140 140 110 160` |
| **Python 3** | `collections.deque` | `24.6387 ms` | `0.002464 ms` | `140 140 110 160` |

### Sample Console Output

```text
Enter number of readings (n) and window size (k): 6 3
Enter all latency/CPU values separated by spaces: 50 140 90 110 70 160

=======================================================
Running C
=======================================================
Peak Latency/CPU per Window (4 windows): 140 140 110 160
Total Execution Time (10000 runs): 1.0000 ms
Average Execution Time per Run: 0.000100 ms

=======================================================
Running Java
=======================================================
Peak Latency/CPU per Window (4 windows): 140 140 110 160
Total Execution Time (10000 runs): 7.9593 ms
Average Execution Time per Run: 0.000796 ms

=======================================================
Running Python
=======================================================
Peak Latency/CPU per Window (4 windows): 140 140 110 160
Total Execution Time (10000 runs): 24.6387 ms
Average Execution Time per Run: 0.002464 ms
```

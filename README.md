Real-Time Server CPU & API Latency Spike TrackerA high-performance Sliding-Window Maximum implementation using a Monotonic Decreasing Deque, benchmarked across C, Java, and Python.OverviewModern cloud services, API gateways, and compute clusters emit continuous streams of server CPU utilization and API response latency metrics. To detect spikes early and trigger alerts or auto-scaling before Service Level Agreement (SLA) violations occur, monitoring pipelines compute the maximum reading across every contiguous window of size $k$ in real time.A naive sliding-window scan recomputes the maximum across $k$ elements for each of the $n - k + 1$ windows ($\Theta(n \cdot k)$). By maintaining candidate indices inside a Monotonic Decreasing Double-Ended Queue (Deque), each reading enters and leaves the structure at most once—reducing total runtime to $\Theta(n)$ with $\Theta(k)$ auxiliary space.Repository Structuredaa_latency_deque/
├── src/
│   ├── latency_deque.c       # C implementation using a manual array-based index deque
│   ├── LatencyDeque.java     # Java implementation using java.util.ArrayDeque<Integer>
│   └── latency_deque.py      # Python implementation using collections.deque
├── data/
│   ├── input_6.txt           # Sample validation dataset (n = 6, k = 3)
│   ├── input_10000.txt       # Benchmark dataset (n = 10,000, k = 100)
│   ├── input_100000.txt      # Benchmark dataset (n = 100,000, k = 100)
│   └── input_1000000.txt     # Benchmark dataset (n = 1,000,000, k = 100)
├── run_all.py                # Unified runner executing C, Java, and Python on identical inputs
└── README.md                 # Project documentation and usage guide
How the Algorithm WorksGiven an input sequence arr[0..n-1] of length $n$ and window length $k$ ($1 \le k \le n$), the deque (dq) stores array indices whose corresponding values remain in strictly decreasing order from front to back:Evict Expired Front Index: While dq is non-empty and dq.front() <= i - k, pop from the front.Prune Dominated Back Indices: While dq is non-empty and arr[dq.back()] <= arr[i], pop from the back.Insert Current Index: Push index i to the back of dq.Record Window Maximum: Once $i \ge k - 1$, record arr[dq.front()] as the peak for window $[i - k + 1, i]$.Complexity AnalysisMetricComplexityDetailsBest-Case Time$\Theta(n)$Strictly decreasing inputs perform 0 back pops; each index is pushed once and popped at most once.Average-Case Time$\Theta(n)$Amortized $O(1)$ per incoming telemetry reading.Worst-Case Time$\Theta(n)$Monotonically non-decreasing inputs perform at most $n - 1$ back pops across all $n$ steps ($\le 3n$ total deque ops).Auxiliary Space$\Theta(k)$At most $k$ active indices reside in the deque at any time (plus $\Theta(n - k + 1)$ output storage).PrerequisitesC: GCC (gcc) with -O2 optimization supportJava: JDK (javac and java)Python: Python 3.10+ (python / py)Build & Run1. Run All Three Languages Together (run_all.py)py run_all.py
Sample Input:Enter number of readings (n) and window size (k): 6 3
Enter all latency/CPU values separated by spaces: 50 140 90 110 70 160
Expected Output:Peak Latency/CPU per Window (4 windows): 140 140 110 160
2. Compile & Run IndividuallyCgcc -Wall -Wextra -O2 src/latency_deque.c -o src/latency_deque
./src/latency_deque < data/input_6.txt
(On Windows: gcc -Wall -Wextra -O2 src\latency_deque.c -o src\latency_deque.exe and src\latency_deque.exe < data\input_6.txt)Javajavac src/LatencyDeque.java
java -cp src LatencyDeque < data/input_6.txt
Pythonpython src/latency_deque.py < data/input_6.txt
Large-Scale Benchmarking (10^4, 10^5, 10^6)Tip: For large inputs (n >= 100,000), set REPEAT = 10 in src/latency_deque.c (and recompile), src/LatencyDeque.java, and src/latency_deque.py so benchmarks complete quickly while preserving warm-up passes.Generate random telemetry datasets (k = 100):python -c "import os, random; os.makedirs('data', exist_ok=True); [open(f'data/input_{n}.txt','w').write(f'{n} 100\n' + ' '.join(str(random.randint(10, 500)) for _ in range(n)) + '\n') for n in (10000, 100000, 1000000)]"
Run benchmarks across input sizes (filtering output to display execution timings):py run_all.py < data/input_10000.txt | findstr /C:"Running " /C:"Total Execution" /C:"Average Execution"
py run_all.py < data/input_100000.txt | findstr /C:"Running " /C:"Total Execution" /C:"Average Execution"
py run_all.py < data/input_1000000.txt | findstr /C:"Running " /C:"Total Execution" /C:"Average Execution"
Runtime ObservationsAsymptotic Consistency: All three implementations exhibit linear $\Theta(n)$ scaling as $n$ grows from $10^4$ to $10^6$.Constant-Factor Trade-offs:C (gcc -O2): Lowest latency and memory footprint using native machine code and a flat int* buffer.Java (ArrayDeque<Integer>): Fast steady-state throughput via JIT compilation, with slight overhead from Integer object boxing.Python (collections.deque): Concise implementation backed by C deque primitives, with higher per-iteration overhead from Python's interpreter loop.

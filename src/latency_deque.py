from collections import deque
import sys
import time

REPEAT = 10000


def sliding_window_max(arr: list[int], k: int) -> list[int]:
    dq: deque[int] = deque()
    out: list[int] = []

    for i, val in enumerate(arr):
        while dq and dq[0] <= i - k:
            dq.popleft()
        while dq and arr[dq[-1]] <= val:
            dq.pop()
        dq.append(i)

        if i >= k - 1:
            out.append(arr[dq[0]])

    return out


def main() -> None:
    try:
        header = input("Enter number of readings (n) and window size (k): ").strip().split()
    except EOFError:
        return

    if len(header) < 2:
        print("Invalid input. Ensure 1 <= k <= n.", file=sys.stderr)
        return

    n = int(header[0])
    k = int(header[1])
    if n <= 0 or k <= 0 or k > n:
        print("Invalid input. Ensure 1 <= k <= n.", file=sys.stderr)
        return

    print(f"Enter {n} latency/CPU values (space or newline separated): ", end="", flush=True)
    tokens: list[str] = []
    while len(tokens) < n:
        line = sys.stdin.readline()
        if not line:
            break
        tokens.extend(line.strip().split())

    if len(tokens) < n:
        print(f"Expected {n} values, received {len(tokens)}.", file=sys.stderr)
        return

    arr = [int(x) for x in tokens[:n]]

    # Warm-up run
    out = sliding_window_max(arr, k)

    # Measure execution time over REPEAT iterations
    t0 = time.perf_counter()
    for _ in range(REPEAT):
        out = sliding_window_max(arr, k)
    t1 = time.perf_counter()

    total_ms = (t1 - t0) * 1000.0
    avg_ms = total_ms / REPEAT

    print(f"\nPeak Latency/CPU per Window ({len(out)} windows): {' '.join(map(str, out))}")
    print(f"Total Execution Time ({REPEAT} runs): {total_ms:.4f} ms")
    print(f"Average Execution Time per Run: {avg_ms:.6f} ms")


if __name__ == "__main__":
    main()
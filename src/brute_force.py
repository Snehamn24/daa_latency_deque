import sys
import time


def brute_force_max(arr: list[int], k: int) -> list[int]:
    windows = len(arr) - k + 1
    out = [0] * windows
    for i in range(windows):
        cur_max = arr[i]
        for j in range(1, k):
            if arr[i + j] > cur_max:
                cur_max = arr[i + j]
        out[i] = cur_max
    return out


def token_stream():
    for line in sys.stdin:
        for tok in line.split():
            yield int(tok)


def main() -> None:
    runs = int(sys.argv[1]) if len(sys.argv) >= 2 else 1000
    tokens = token_stream()

    print("Enter number of time intervals (n): ", end="", flush=True)
    n = next(tokens)

    print("Enter sliding window size (k): ", end="", flush=True)
    k = next(tokens)

    if n <= 0 or k <= 0 or k > n or runs <= 0:
        raise ValueError(f"Invalid parameters: n={n}, k={k}, runs={runs}")

    print(f"Enter {n} latency/CPU metric values:", flush=True)
    arr = [next(tokens) for _ in range(n)]

    if n <= 20:
        out = brute_force_max(arr, k)
        print(f"Peak Latency/CPU per Window ({len(out)} windows):", *out)

    start = time.perf_counter()
    for _ in range(runs):
        brute_force_max(arr, k)
    end = time.perf_counter()

    total_ms = (end - start) * 1000.0
    avg_ms = total_ms / runs

    print(f"Total Execution Time ({runs} runs): {total_ms:.4f} ms")
    print(f"Average Execution Time per Run: {avg_ms:.6f} ms")


if __name__ == "__main__":
    main()
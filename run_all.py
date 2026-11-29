from pathlib import Path
import subprocess
import sys


def main() -> None:
    repo = Path(__file__).resolve().parent
    c_exe = repo / "src" / "latency_deque.exe"
    java_src = repo / "src" / "LatencyDeque.java"
    py_src = repo / "src" / "latency_deque.py"

    subprocess.run(["javac", str(java_src)], check=True)

    if len(sys.argv) > 1:
        payload = Path(sys.argv[1]).read_text(encoding="utf-8")
        first_line = payload.splitlines()[0]
        print(f"Loaded file: {sys.argv[1]} ({first_line})")
    else:
        header = input("Enter number of readings (n) and window size (k): ").strip()
        parts = header.split()
        if len(parts) < 2:
            print("Invalid input. Ensure 1 <= k <= n.", file=sys.stderr)
            return
        n, k = int(parts[0]), int(parts[1])
        if n <= 0 or k <= 0 or k > n:
            print("Invalid input. Ensure 1 <= k <= n.", file=sys.stderr)
            return
        raw_vals = input(f"Enter {n} latency/CPU values: ").strip()
        payload = f"{n} {k}\n{raw_vals}\n"

    runs = [
        ("C", [str(c_exe)]),
        ("Java", ["java", "-cp", str(repo / "src"), "LatencyDeque"]),
        ("Python", [sys.executable, str(py_src)]),
    ]

    for lang, cmd in runs:
        print("\n" + "=" * 55)
        print(f"Running {lang}: {' '.join(cmd)}")
        print("=" * 55)
        proc = subprocess.run(cmd, input=payload, text=True, capture_output=True)
        # Print only the summary/timing lines so 1,000,000 numbers don't flood the screen
        for line in proc.stdout.splitlines():
            if "Peak Latency/CPU" in line:
                preview = line[:95] + (" ... [truncated]" if len(line) > 95 else "")
                print(preview)
            elif "Execution Time" in line:
                print(line)
        if proc.stderr:
            print(proc.stderr.strip(), file=sys.stderr)


if __name__ == "__main__":
    main()
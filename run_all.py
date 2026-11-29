
from pathlib import Path
import subprocess
import sys


def main():
    repo = Path(__file__).resolve().parent
    src = repo / "src"

    c_exe = src / "latency_deque.exe"
    java_src = src / "LatencyDeque.java"
    py_src = src / "latency_deque.py"

    # Compile Java first
    try:
        subprocess.run(["javac", str(java_src)], check=True)
        print("Java compilation successful.")
    except subprocess.CalledProcessError:
        print("Java compilation failed.")
        return

    # Get input only once
    if len(sys.argv) > 1:
        payload = Path(sys.argv[1]).read_text(encoding="utf-8")
        print(f"Loaded input file: {sys.argv[1]}")
    else:
        header = input("Enter number of readings (n) and window size (k): ").strip()
        raw_vals = input("Enter all latency/CPU values separated by spaces: ").strip()
        payload = header + "\n" + raw_vals + "\n"

    # Commands for all three languages
    runs = [
        ("C", [str(c_exe)]),
        ("Java", ["java", "-cp", str(src), "LatencyDeque"]),
        ("Python", [sys.executable, str(py_src)]),
    ]

    # Run all programs with the SAME input
    for lang, cmd in runs:
        print("\n" + "=" * 55)
        print(f"Running {lang}")
        print("=" * 55)

        try:
            proc = subprocess.run(
                cmd,
                input=payload,
                text=True,
                capture_output=True
            )

            if proc.returncode != 0:
                print(f"{lang} exited with error code {proc.returncode}")

            if proc.stdout:
                print(proc.stdout)

            if proc.stderr:
                print("Errors:")
                print(proc.stderr)

        except OSError as e:
            print(f"Could not run {lang}: {e}")
            print("Skipping this language and continuing...")
            continue


if __name__ == "__main__":
    main()

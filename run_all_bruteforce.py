
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"

# Update these filenames if your actual source names are different.
JAVA_FILE = SRC / "BruteForce.java"
PYTHON_FILE = SRC / "brute_force.py"
JAVA_CLASS = "BruteForce"


def run_program(title, command, input_data):
    print("=" * 55)
    print(f"Running {title}")
    print("=" * 55)

    try:
        result = subprocess.run(
            command,
            input=input_data,
            capture_output=True,
            text=True,
            cwd=ROOT,
            timeout=900
        )

        if result.stdout:
            print(result.stdout)

        if result.stderr:
            print(result.stderr)

        if result.returncode != 0:
            print(f"Program exited with code {result.returncode}")

    except subprocess.TimeoutExpired:
        print(f"{title} timed out.")

    except FileNotFoundError as e:
        print(f"File not found: {e}")

    except Exception as e:
        print(f"Could not run {title}: {e}")


def main():
    input_data = sys.stdin.read()

    if not input_data.strip():
        print("Error: No input received.")
        print("Usage: py run_all_bruteforce.py < data\\input_10000.txt")
        return

    # Compile Java once
    print("Compiling Java Brute Force...")
    try:
        subprocess.run(
            ["javac", str(JAVA_FILE)],
            check=True,
            capture_output=True,
            text=True,
            cwd=ROOT
        )
        print("Java compilation successful.\n")
    except subprocess.CalledProcessError as e:
        print("Java compilation failed:")
        print(e.stderr)
        return

    # Run Java
    run_program(
        "Java (Brute Force)",
        ["java", "-cp", str(SRC), JAVA_CLASS],
        input_data
    )

    # Run Python
    run_program(
        "Python (Brute Force)",
        [sys.executable, str(PYTHON_FILE)],
        input_data
    )


if __name__ == "__main__":
    main()

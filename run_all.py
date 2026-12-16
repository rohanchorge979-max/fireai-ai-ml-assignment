from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).parent

def main():
    print("== Project A: deterministic smoke tests ==")
    subprocess.run([sys.executable, "-m", "pytest", str(ROOT / "project_a" / "tests"), "-q"], check=False)
    print("\n== Project B: synthetic smoke test ==")
    subprocess.run([sys.executable, str(ROOT / "project_b" / "demo.py")], check=False)
    print("\nSmoke run complete. This does NOT replace official tax-calculator checks or NYC 311 raw-data profiling.")

if __name__ == "__main__":
    main()

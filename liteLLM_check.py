import os
import sys

TARGET = "litellm"

def scan_directory(path):
    matches = []

    for root, dirs, files in os.walk(path):
        for name in dirs + files:
            if TARGET in name.lower():
                matches.append(os.path.join(root, name))

    return matches


def main():
    print("🧠 Deep scanning system...\n")

    checked_paths = set()

    # Python paths
    for path in sys.path:
        if os.path.exists(path):
            checked_paths.add(path)

    # System PATH
    for path in os.environ.get("PATH", "").split(os.pathsep):
        if os.path.exists(path):
            checked_paths.add(path)

    results = []

    for path in checked_paths:
        matches = scan_directory(path)
        results.extend(matches)

    if results:
        print("⚠️ Found potential matches:\n")
        for r in results:
            print(f" - {r}")
    else:
        print("✅ No matches found")

if __name__ == "__main__":
    main()

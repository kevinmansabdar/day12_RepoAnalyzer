import os
from collections import Counter, defaultdict

import matplotlib.pyplot as plt

OUTPUT_DIR = "outputs"


def human_bytes(num: int) -> str:
    step = 1024.0
    for unit in ["B", "KB", "MB", "GB"]:
        if num < step:
            return f"{num:.1f} {unit}"
        num /= step
    return f"{num:.1f} TB"


def should_skip_dir(dirname: str) -> bool:
    skip = {".git", ".venv", "node_modules", "__pycache__", "dist", "build", ".next", ".idea", ".vscode"}
    return dirname in skip


def scan_repo(root: str):
    file_ext_counts = Counter()
    dir_file_counts = Counter()
    total_size_by_ext = defaultdict(int)
    biggest_files = []  # (size, relpath)

    for cur, dirs, files in os.walk(root):
        # modify dirs in-place so os.walk doesn't go inside skipped folders
        dirs[:] = [d for d in dirs if not should_skip_dir(d)]

        rel_dir = os.path.relpath(cur, root)
        if rel_dir == ".":
            rel_dir = "."

        for name in files:
            full = os.path.join(cur, name)

            try:
                size = os.path.getsize(full)
            except OSError:
                continue

            ext = os.path.splitext(name)[1].lower() or "(no_ext)"
            file_ext_counts[ext] += 1
            total_size_by_ext[ext] += size
            dir_file_counts[rel_dir] += 1

            relpath = os.path.relpath(full, root)
            biggest_files.append((size, relpath))

    biggest_files.sort(reverse=True, key=lambda x: x[0])
    return file_ext_counts, total_size_by_ext, dir_file_counts, biggest_files[:10]


def save_chart_file_counts(ext_counts: Counter, outpath: str):
    top = ext_counts.most_common(10)
    labels = [k for k, _ in top]
    values = [v for _, v in top]

    plt.figure()
    plt.bar(labels, values)
    plt.title("Top File Types by Count")
    plt.xlabel("Extension")
    plt.ylabel("Number of Files")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(outpath, dpi=200)
    plt.close()


def save_chart_size_by_type(size_by_ext: dict, outpath: str):
    items = sorted(size_by_ext.items(), key=lambda x: x[1], reverse=True)[:10]
    labels = [k for k, _ in items]
    values = [v for _, v in items]

    plt.figure()
    plt.bar(labels, values)
    plt.title("Top File Types by Total Size")
    plt.xlabel("Extension")
    plt.ylabel("Total Size (bytes)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(outpath, dpi=200)
    plt.close()


def save_chart_top_dirs(dir_counts: Counter, outpath: str):
    items = dir_counts.most_common(10)
    labels = [k for k, _ in items][::-1]
    values = [v for _, v in items][::-1]

    plt.figure()
    plt.barh(labels, values)
    plt.title("Top Directories by File Count")
    plt.xlabel("Files")
    plt.tight_layout()
    plt.savefig(outpath, dpi=200)
    plt.close()


def main():
    print("=== Day 12: GitHub Repo Analyzer (Matplotlib) ===")
    print("This scans a folder you choose and generates charts in /outputs.\n")

    repo_path = input("Enter the path to your repo folder (example: .): ").strip() or "."
    repo_path = os.path.abspath(repo_path)

    if not os.path.isdir(repo_path):
        print("That path is not a folder. Try again.")
        return

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    ext_counts, size_by_ext, dir_counts, biggest = scan_repo(repo_path)

    total_files = sum(ext_counts.values())
    total_size = sum(size_by_ext.values())

    print(f"Scanned: {repo_path}")
    print(f"Total files: {total_files}")
    print(f"Total size : {human_bytes(total_size)}\n")

    print("Top file types:")
    for ext, c in ext_counts.most_common(8):
        print(f"  {ext:<10} {c}")

    print("\nBiggest files:")
    for size, path in biggest:
        print(f"  {human_bytes(size):>10}  {path}")

    # Charts
    save_chart_file_counts(ext_counts, os.path.join(OUTPUT_DIR, "file_types_count.png"))
    save_chart_size_by_type(size_by_ext, os.path.join(OUTPUT_DIR, "file_types_size.png"))
    save_chart_top_dirs(dir_counts, os.path.join(OUTPUT_DIR, "top_directories.png"))

    print(f"\n Charts saved in: {OUTPUT_DIR}/")
    print("Open the PNG files and add screenshots to your README if you want.")


if __name__ == "__main__":
    main()

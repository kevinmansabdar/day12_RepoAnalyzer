# Day 12 — GitHub Repo Analyzer (Matplotlib)

This project analyzes any code repository folder and generates simple visual insights using Python + Matplotlib.

## What it does
- Counts file types (ex: .py, .js, .ts, .md)
- Calculates total size by file type
- Finds directories with the most files
- Lists the biggest files in the repo
- Saves charts as PNGs in `outputs/`

## Setup
### 1 Create virtual environment
**Mac/Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate

python -m venv .venv
.venv\Scripts\Activate.ps1

### 2 pip install -r requirements.txt

python analyze_repo.py


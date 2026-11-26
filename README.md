# GeoWatch AI (Basic MVP)

Compares two satellite images of the same area from different dates, detects visible changes with OpenCV, and (in later phases) checks whether the changes overlap a sample land-boundary polygon. Results will be shown in a Streamlit dashboard.

> **Disclaimer:** This is a proof-of-concept. A detected change does **not** prove illegal encroachment or legal ownership. Boundaries are sample polygons in pixel coordinates, not official land records.

---

## 1. Requirements

- Python 3.9 or newer (check with `python --version`)
- Git (check with `git --version`)
- VS Code (recommended)

## 2. First-time setup

Open a terminal and run these commands one by one.

**Step 1: Download the project**

```bash
git clone https://github.com/hasnainkhan87/GeoWatch-AI.git
cd GeoWatch-AI
```

**Step 2: Create a virtual environment**

```bash
python -m venv venv
```

**Step 3: Activate it**

| System | Command |
|--------|---------|
| Windows PowerShell | `venv\Scripts\Activate.ps1` |
| Windows CMD | `venv\Scripts\activate.bat` |
| Mac / Linux | `source venv/bin/activate` |

You should now see `(venv)` at the start of your terminal line.

> If PowerShell says "running scripts is disabled", run this once, then activate again:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

**Step 4: Install the libraries**

```bash
pip install -r requirements.txt
```

**Step 5: Verify the setup**

```bash
python check_setup.py
```

Expected: version numbers for Python, OpenCV, NumPy, Streamlit and Shapely, then `Setup OK!`.

## 3. Every time you come back to work

```bash
cd GeoWatch-AI
venv\Scripts\Activate.ps1      # (Mac/Linux: source venv/bin/activate)
git pull                       # get the latest changes
```

## 4. Running the current code

Run these from the project folder with `(venv)`

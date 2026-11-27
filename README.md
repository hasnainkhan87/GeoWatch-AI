
# GeoWatch AI (Basic MVP)

Compares two satellite images of the same area from different dates, detects visible changes with OpenCV, and checks whether the changes overlap a sample land-boundary polygon. Results are displayed in an interactive Streamlit dashboard with change masks, highlighted regions, boundary statistics and alerts.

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

Run these from the project folder with `(venv)` activated.

**Test change detection**

```bash
python view_mask.py
```

Generates the change mask using the sample satellite images in the `data` folder.

**Test boundary analysis**

```bash
python boundary_check.py
```

Displays the sample land boundary, boundary mask, overlap mask and boundary analysis statistics. Run `view_mask.py` first to generate the change mask.

**Run the Streamlit dashboard**

```bash
streamlit run app.py
```

The dashboard opens in your browser at:

http://localhost:8501

To use the dashboard:

1. Upload the before and after satellite images.
2. Adjust the detection threshold if required (default: 80).
3. Click **Run Analysis**.
4. View the monitoring statistics and alert.
5. Navigate between the Image Comparison, Change Detection and Boundary Analysis tabs.

Both images must have matching dimensions and represent the same geographically aligned area.

## 5. Main project files

| File | Purpose |
|------|---------|
| `check_setup.py` | Verifies the environment and installed libraries |
| `image_processing.py` | Image preprocessing, comparison and change detection |
| `view_mask.py` | Tests change detection and generates the change mask |
| `boundary_check.py` | Boundary creation, overlap detection, statistics and alerts |
| `app.py` | Interactive Streamlit dashboard |
| `.streamlit/config.toml` | Dashboard colour theme |
| `requirements.txt` | Required Python libraries |
| `data/` | Sample satellite images and generated outputs |
| `README.md` | Project documentation |

## 6. Current features

- Satellite image upload and dimension validation.
- Image preprocessing using OpenCV.
- Pixel-based change detection.
- Adjustable detection threshold.
- Noise removal and small-region filtering.
- Difference image and change mask generation.
- Red highlighting of detected changes.
- Sample land-boundary polygon creation.
- Detection of changes within the boundary.
- Overall and boundary-specific change percentages.
- Automatic monitoring alerts.
- Interactive Streamlit dashboard with separate result tabs.
- Session state to preserve analysis results.

## 7. Alert logic

| Boundary change | Status |
|-----------------|--------|
| 0% | No change detected |
| Above 0% and below 5% | Minor change detected |
| 5% or above | Potential encroachment - Review required |

The 5% alert threshold is experimental and is used only for the basic MVP.

## 8. Project progress

- [x] Phase 1 - Environment setup
- [x] Phase 2 - Image loading and preprocessing
- [x] Phase 3 - Image comparison and change detection
- [x] Phase 4 - Land-boundary checking
- [x] Phase 5 - Streamlit dashboard
- [ ] Phase 6 - Integration and testing
- [ ] Phase 7 - Final documentation

## 9. Current limitations

- Uses pixel-based change detection, not a trained AI/ML model.
- Requires geographically aligned satellite images.
- Uses a fixed sample boundary instead of official land boundaries.
- Lighting, shadows and seasonal differences may affect detection.
- Detected changes require manual verification.


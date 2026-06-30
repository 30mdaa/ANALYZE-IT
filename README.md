<div align="center">

# ANALYZ IT

**A desktop data analysis and real-time visualization tool built with Python & Tkinter**

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green?style=for-the-badge)
![Matplotlib](https://img.shields.io/badge/Charts-Matplotlib-orange?style=for-the-badge&logo=matplotlib)
![Google Sheets](https://img.shields.io/badge/Google%20Sheets-API-brightgreen?style=for-the-badge&logo=googlesheets&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-purple?style=for-the-badge)

</div>

---

## Overview

**ANALYZ IT** is a desktop application that transforms raw sensor or tabular data into clear, interactive charts and real-time gauge dashboards. It bridges **Google Sheets** and local **CSV files**, giving users a seamless path from live data collection to instant visualization — all within a clean, multi-panel GUI.

The tool is designed for engineers, researchers, and analysts who need to monitor time-series data (temperature, pressure, volume, gas levels, etc.) without writing any additional code.

---

## Features

| Feature                       | Description                                                                             |
| ----------------------------- | --------------------------------------------------------------------------------------- |
| **Email Verification**        | Secure sign-in flow using a one-time 6-digit code sent via Gmail SMTP (3-minute expiry) |
| **Google Sheets Integration** | Connect to any shared Google Sheet via URL and pull data instantly into a local CSV     |
| **Custom Dashboard Builder**  | Configure up to 6 charts (bar, multi-line, area) with custom axes and titles            |
| **Live Gauge Panel**          | Animated semicircle gauges that auto-refresh every second from the latest CSV row       |
| **Real-time Data Polling**    | Incremental sheet polling — only fetches new rows, avoiding redundant API calls         |
| **CSV Export**                | All ingested data is written to `table_output.csv` with datetime-merged timestamps      |

---

## Project Structure

```
ANALYZ_IT/
│
├── final.py                  # Main application entry point — GUI, layout, and navigation
├── plotting_functions.py     # Chart rendering: bar, multi-line, area charts + dashboard grid
├── decision_making.py        # Input parsing — maps user strings to plot functions and column data
├── sheet_functions.py        # Google Sheets API integration, CSV read/write utilities
├── signup.py                 # Standalone CLI email-verification utility (prototype)
├── table_output.csv          # Local data store — written from Google Sheets or CSV upload
```

---

## Application Windows

The application is organized into **three navigable panels** accessible from the top toolbar:

### 1. Main Window
- System overview description
- **Email verification** — enter your email, receive a 6-digit code, verify to proceed
- **Google Sheets connector** — paste your sheet URL, enter column names, and fetch data
- **Dashboard configurator** — choose the number of graphs, types, axis values, and titles

### 2. Graphs Window
- Dynamically renders the configured dashboard of up to **6 charts**
- Supports **Matplotlib navigation toolbar** per chart (zoom, pan, save)
- Chart types available:
  - `bar` — vertical bar chart
  - `multi` — multi-line chart (multiple Y series on one plot)
  - `area` — stacked area chart with transparency

### 3. ⏱️ Live Data Window
- Displays **animated semicircle gauges** — one per data column (excluding timestamp)
- Each gauge has a configurable min/max range
- Auto-refreshes every **1 second** by reading the last row of `table_output.csv`
- Click **"Run Gauges"** to start the animation

---

##  Getting Started

### Prerequisites

- Python **3.8 or higher**
- A Google Cloud project with a **Service Account** that has Google Sheets & Drive API access
- A Gmail account with an **App Password** enabled (for email verification)

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/ANALYZ_IT.git
cd ANALYZ_IT
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

> **Note:** If `requirements.txt` is not present, install manually:
> ```bash
> pip install tkinter matplotlib pandas numpy gspread google-auth
> ```

### 4. Configure Google Service Account

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a project and enable the **Google Sheets API** and **Google Drive API**
3. Create a **Service Account** and download its JSON key file
4. Place the JSON file in the project root and update the filename in `sheet_functions.py`:
   ```python
   SERVICE_ACCOUNT_FILE = "your-service-account-file.json"
   ```
5. Share your Google Sheet with the service account email (e.g., `analyzeit.tool@gmail.com`)

### 5. Run the Application

```bash
python final.py
```

---

##  Usage Guide

### Connecting to Google Sheets

1. Open the **Main** tab
2. Enter your email and complete the **email verification** step
3. Paste your Google Sheet URL in the *"Enter your sheet URL"* field
4. Enter your column names separated by commas (e.g., `time,temp,press,volume,gas`)
5. Click **"Get data"** — data is saved to `table_output.csv`

### Building a Dashboard

1. Select the **number of graphs** (1–6) using radio buttons
2. Enter graph types separated by commas (e.g., `bar,multi,area`)
3. Enter column names for:
   - **X-axis values** (comma-separated column names)
   - **Y-axis values** (space-separated groups; use comma within a group for multi-line)
   - **X-axis labels**, **Y-axis labels**, and **Graph titles**
4. Click **"Create My Dashboard"** — the Graphs tab opens automatically

**Y-axis input example for multi-line charts:**
```
temp,press gas,volume
```
This creates two charts: one with `temp` & `press` lines, another with `gas` & `volume` lines.

### Viewing Live Gauges

1. Navigate to the **Live Data** tab
2. Click **"Run Gauges"** to start the real-time animation
3. Gauges update every second reading the latest row in `table_output.csv`

---

##  Dependencies

| Package              | Purpose                                          |
| -------------------- | ------------------------------------------------ |
| `tkinter`            | Desktop GUI framework                            |
| `matplotlib`         | Chart rendering and animation                    |
| `pandas`             | CSV read/write and DataFrame manipulation        |
| `numpy`              | Numerical utilities for gauge angle calculations |
| `gspread`            | Google Sheets API client                         |
| `google-auth`        | Google Service Account authentication            |
| `smtplib` *(stdlib)* | Email delivery for verification codes            |

---

##  Configuration Reference

### `sheet_functions.py`

| Variable               | Default                     | Description                                  |
| ---------------------- | --------------------------- | -------------------------------------------- |
| `SERVICE_ACCOUNT_FILE` | `"industrial-pad-....json"` | Path to Google Service Account JSON key      |
| `used_APIs`            | Sheets + Drive              | OAuth2 scopes granted to the service account |

### `final.py`

| Variable         | Default                              | Description                                   |
| ---------------- | ------------------------------------ | --------------------------------------------- |
| `SENDER_EMAIL`   | ``                                   | Gmail address used to send verification codes |
| `EMAIL_PASSWORD` | App Password                         | Gmail App Password (16-character string)      |
| `limits`         | `[[0,50],[0,1.5],[0,1000],[-10,20]]` | Min/max range for each live gauge             |

---

##  Important Notes

- **Service account credentials** (`*.json`) and **email app passwords** are currently hardcoded. For production use, move these to environment variables or a `.env` file and add the JSON file to `.gitignore`.
- The Google Sheet must be **shared** with the service account email before data can be fetched.
- The live gauge panel reads `table_output.csv` on startup — ensure this file exists before launching, or the application will crash. A default/empty CSV should be provided.
- The `table_output.csv` data format expects the **first two columns** to be date and time (they are merged into a single datetime column on import).

---

##  Security Recommendations

```bash
# Add sensitive files to .gitignore
echo "*.json" >> .gitignore
echo ".env" >> .gitignore
```

Move credentials to environment variables:

```python
import os
SERVICE_ACCOUNT_FILE = os.getenv("GOOGLE_SA_FILE", "credentials.json")
EMAIL_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")
```

---

##  Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a new branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m "Add: your feature description"`
4. Push to the branch: `git push origin feature/your-feature-name`
5. Open a **Pull Request**

---



<div align="center">

Made  using Python · Matplotlib · Google Sheets API

</div>

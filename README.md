# PLC → MES Bridge


**Status:** Work-in-progress. This repo is a *skeleton project* to show my intent of bridging **PLC/SCADA signals (OT)** into **MES-level KPIs (IT)**



##  What This Is
This project simulates **machine-level data** and rolls it up into **basic performance metrics**:

**Generator (`src/generator.py`)**  
  Creates a CSV (`data/sample_stream.csv`) with simulated signals:  
  `line_speed`, `temp`, `vibration`, `parts_in`, `parts_out`, `scrap_flag`.

**Bridge (`src/bridge.py`)**  
  Loads the CSV and creates a *time window* of recent data.

  **KPIs (`src/kpis.py`)**  
  Calculates simplified metrics:  
  - Throughput (parts/hour)  
  - Scrap Rate (%)  
  - Availability (runtime % based on speed)  
  - Quality (1 – scrap rate)  
  - OEE = Availability × Quality (Aiming to add performance factor)

  **Dashboard (`dashboard.py`)**  
  Minimal Streamlit app showing:  
  - KPI metrics across the top  
  - Simple line chart of line speed  
  - Sidebar status panel (data path, file exists)  
  - Button to **generate sample data** (so you don’t need to run a script separately)





##  How To Run

### 1. Create environment

py -3.12 -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt

### 2. Launch dashboard
streamlit run dashboard.py

### 3. Generate data
Use sidebard button or run manually:
python src\generator.py --seconds 300 (example)




## Project Structure 

PLC-Bridge-skeleton/
│── dashboard.py
│── requirements.txt
│── README.md
│
├── src/
│   ├── generator.py
│   ├── bridge.py
│   └── kpis.py
│
├── data/
│   └── sample_stream.csv   # created at runtime
│
└── docs/
    └── data_dictionary.md

(Alarms not added to this commit, work in progress)




## What's next? 

### Alarms(alarms.py)
 - Adds thresholds for motor temperature and vibration
 - Will display CRITICAL / WARNING / INFO messages in dashboard
 - Active alarms panel in dashboard

 ### Work Order progress
 - Will add WO id's to show completion bar
 - Tracking of multiple orders and parts based on identity

### MES-style extentions
- Scrap reason codes + Pareto chart
- Downtime tracking



## Author

Ezra W.
Industrial & Systems Engineering (Grad: May 2026)

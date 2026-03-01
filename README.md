# 🔍 Protocol Deviation Detector — Clinical Trial Monitoring

## Overview
Automated detection system for protocol deviations in clinical trials, 
simulating the kind of data review performed by a **Central Monitor (CM)** 
or **Assistant CRA** using EDC and CTMS platforms.

Built on a simulated dataset of **80 patients across 4 Argentine sites**, 
modeled after real clinical trial structures under **ICH-GCP E6(R3)** guidelines.

## What It Detects
| Deviation Type | Description |
|---|---|
| Visit Out of Window | Visit performed outside the ±5 day protocol window |
| Missing Visit Date | No date recorded — data integrity flag |
| Lab Value Out of Range | Result outside normal reference range — safety flag |

## Key Results
- **207 deviations detected** across 80 patients
- **PAT-017** flagged as highest-risk patient (7 deviations)
- **Glucose** was the most frequent out-of-range lab value
- All 4 sites showed similar deviation rates — no single outlier site

## Visualizations
![Deviation Report](deviation_report.png)

## Clinical Context
This project reflects skills directly applicable to:
- Remote source data verification (SDV)
- Protocol deviation identification and escalation
- Site performance monitoring
- Data integrity checks in EDC systems

## Tools
- Python 3.13 · pandas · matplotlib · seaborn
- Dataset: simulated based on ICH-GCP clinical trial structure

## Author
María Paula Vera Morandini — Biochemist | Clinical Research & Health Data Analyst  
[LinkedIn](https://www.linkedin.com/in/maria-paula-vera-morandini-43b284399/) | 
[Portfolio](https://mariapaulaveram.github.io/portfolio/)
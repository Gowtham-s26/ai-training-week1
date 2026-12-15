# IBM HR Analytics — Employee Attrition Analysis

## Project Overview
End-to-end exploratory data analysis investigating key drivers of employee attrition (1,470 employees, 16.12% baseline attrition rate) across compensation, overtime workload, tenure, and departments.

## Project Structure
```text
employee-attrition-analysis/
├── data/
│   ├── WA_Fn-UseC_-HR-Employee-Attrition.csv   # Raw dataset
│   └── clean_data.csv                          # Cleaned & validated dataset
├── notebooks/
│   ├── 01_data_kickoff.ipynb                   # Initial inspection & business questions
│   ├── 02_data_cleaning.ipynb                  # Missing value, type, duplicate & outlier handling
│   ├── 03_exploratory_analysis.ipynb           # Summary stats, groupby, correlations & budget merge
│   └── 04_visualisations.ipynb                 # 5 core charts & one-page executive summary
├── reports/
│   ├── figures/                                # Exported high-resolution PNG charts
│   └── attrition_report.html                   # Exported HTML report (via nbconvert)
├── requirements.txt                            # Python dependencies
└── README.md                                   # Project documentation & setup guide
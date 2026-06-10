# Program Status Reporting Agent

An AI-powered Program Status Reporting Agent built using Python, Streamlit, and Ollama (Llama 3.2).

The agent analyzes project or program updates and automatically generates:

- Executive Summary
- Overall Program Status (Green / Amber / Red)
- Key Accomplishments
- Risks
- Issues
- Upcoming Activities

It also provides a PMO-style dashboard and exports reports to Excel.

---

## Features

### Program Health Assessment
Uses rule-based logic to determine Program Status:

- Green
- Amber
- Red

### Executive Reporting
Generates leadership-ready status reports using Llama 3.2 running locally through Ollama.

### PMO Dashboard
Displays:

- Overall Program Status
- Risks Count
- Issues Count
- Accomplishments Count

### Excel Export
Exports:

- Dashboard Summary
- Executive Report

to an Excel workbook.

---

## Technology Stack

- Python
- Streamlit
- Ollama
- Llama 3.2
- Pandas
- OpenPyXL

---

## Project Structure

program-status-reporting-agent/

├── app.py

├── prompts.py

├── report_generator.py

└── README.md

---

